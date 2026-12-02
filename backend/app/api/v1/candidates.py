"""Candidate profile and resume endpoints."""

from pathlib import Path
from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile, status
from fastapi.responses import FileResponse
from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.config import get_settings
from app.core.deps import get_current_user, require_roles
from app.models.candidate import Candidate, CandidateStatus
from app.models.job import JobRequisition
from app.models.user import User, UserRole
from app.schemas.candidate import (
    CandidateCreate,
    CandidateListResponse,
    CandidateRead,
    CandidateSkillMatchResponse,
    CandidateSkillsResponse,
    CandidateUpdate,
    ResumeUploadResponse,
    SkillVisualizationResponse,
)
from app.schemas.resume_analysis import ResumeAnalysisResponse
from app.services.resume_analysis import (
    ResumeAnalysisError,
    ResumeDocumentError,
    analyze_resume,
)

router = APIRouter(prefix="/candidates", tags=["Candidates"])
STAFF_ROLES = (UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN)
UPLOAD_DIR = Path(__file__).resolve().parents[4] / "uploads" / "resumes"
MAX_SIZE = 5 * 1024 * 1024
READ_CHUNK_SIZE = 64 * 1024


def _skill_record(raw: object) -> dict[str, str | None]:
    if isinstance(raw, str) and raw.strip():
        return {
            "name": raw.strip(),
            "category": None,
            "source": "Candidate profile",
            "evidence": None,
            "verification_status": "not_assessed",
        }
    if isinstance(raw, dict) and str(raw.get("name", "")).strip():
        evidence = raw.get("evidence_text") or raw.get("evidence") or raw.get("source_reference")
        return {
            "name": str(raw["name"]).strip(),
            "category": str(raw.get("category") or raw.get("skill_category") or "") or None,
            "source": str(raw.get("source") or "Candidate profile"),
            "evidence": str(evidence) if evidence else None,
            "verification_status": str(
                raw.get("verification_status") or ("demonstrated" if evidence else "not_assessed")
            ),
        }
    return {}


def _skills(candidate: Candidate) -> list[dict[str, str | None]]:
    return [
        item
        for item in (_skill_record(raw) for raw in (candidate.skills or []))
        if item
    ]


def _authorize_candidate_view(candidate: Candidate, user: User) -> None:
    if user.role == UserRole.CANDIDATE and candidate.email.casefold() != user.email.casefold():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only access your own candidate profile",
        )
    if user.role not in (*STAFF_ROLES, UserRole.CANDIDATE):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Role is not authorized")


def _match(candidate: Candidate, job: JobRequisition) -> dict:
    indexed = {item["name"].casefold(): item for item in _skills(candidate)}

    def comparison(names: list, requirement_type: str) -> list[dict]:
        rows = []
        for raw in names or []:
            name = str(raw.get("name") if isinstance(raw, dict) else raw).strip()
            if not name:
                continue
            skill = indexed.get(name.casefold())
            evidence = skill.get("evidence") if skill else None
            state = "not_demonstrated_in_available_data"
            if skill and evidence:
                state = "demonstrated"
            elif skill:
                state = "partially_evidenced"
            rows.append(
                {
                    "skill_name": name,
                    "requirement_type": requirement_type,
                    "status": state,
                    "evidence": evidence,
                    "source": skill.get("source") if skill else None,
                }
            )
        return rows

    return {
        "candidate_id": candidate.id,
        "job": {"id": job.id, "title": job.title},
        "required": comparison(job.required_skills, "required"),
        "preferred": comparison(job.preferred_skills, "preferred"),
        "methodology": (
            "Comparison uses only skills explicitly recorded on the candidate profile and "
            "evidence text stored with those skills. It supports review and is not a hiring decision."
        ),
    }


@router.get("/", response_model=CandidateListResponse)
def list_candidates(
    q: str | None = Query(default=None, max_length=100),
    candidate_status: CandidateStatus | None = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> CandidateListResponse:
    stmt = select(Candidate)
    if q:
        stmt = stmt.where(
            or_(Candidate.full_name.ilike(f"%{q}%"), Candidate.email.ilike(f"%{q}%"))
        )
    if candidate_status is not None:
        stmt = stmt.where(Candidate.status == candidate_status)
    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(
        stmt.order_by(Candidate.created_at.desc())
        .offset((page - 1) * size)
        .limit(size)
    ).all()
    return CandidateListResponse(items=items, total=total, page=page, size=size)


@router.post("/", response_model=CandidateRead, status_code=status.HTTP_201_CREATED)
def create_candidate(
    payload: CandidateCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*STAFF_ROLES)),
) -> CandidateRead:
    email = str(payload.email).strip().lower()
    if db.scalar(select(Candidate).where(func.lower(Candidate.email) == email)):
        raise HTTPException(status_code=409, detail="A candidate with this email already exists")
    candidate = Candidate(
        **payload.model_dump(exclude={"email"}),
        email=email,
        created_by=user.id,
    )
    db.add(candidate)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        constraint_name = getattr(getattr(exc.orig, "diag", None), "constraint_name", None)
        if constraint_name != "ix_candidates_email":
            raise
        raise HTTPException(
            status_code=409,
            detail="A candidate with this email already exists",
        ) from exc
    db.refresh(candidate)
    return CandidateRead.model_validate(candidate)


@router.get("/{cid}", response_model=CandidateRead)
def get_candidate(
    cid: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> CandidateRead:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    _authorize_candidate_view(candidate, user)
    return CandidateRead.model_validate(candidate)


@router.get("/{cid}/skills", response_model=CandidateSkillsResponse)
def get_candidate_skills(
    cid: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> CandidateSkillsResponse:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    _authorize_candidate_view(candidate, user)
    skills = _skills(candidate)
    return CandidateSkillsResponse(candidate_id=candidate.id, items=skills, total=len(skills))


@router.get("/{cid}/skill-visualization", response_model=SkillVisualizationResponse)
def skill_visualization(
    cid: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> SkillVisualizationResponse:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    _authorize_candidate_view(candidate, user)
    skills = _skills(candidate)
    with_evidence = [skill for skill in skills if skill.get("evidence")]
    return SkillVisualizationResponse(
        candidate_id=candidate.id,
        summary={
            "total_skills": len(skills),
            "evidence_available": len(with_evidence),
            "requiring_verification": len(skills) - len(with_evidence),
        },
        skills=skills,
        radar_dimensions=[],
        radar_note=(
            "No evaluation dimensions are shown until documented assessment data is available. "
            "Resume and profile skills alone are not scored."
        ),
    )


@router.get("/{cid}/skill-match/{jid}", response_model=CandidateSkillMatchResponse)
def skill_match(
    cid: UUID,
    jid: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> CandidateSkillMatchResponse:
    candidate = db.get(Candidate, cid)
    job = db.get(JobRequisition, jid)
    if candidate is None or job is None:
        raise HTTPException(status_code=404, detail="Candidate or job not found")
    return CandidateSkillMatchResponse.model_validate(_match(candidate, job))


@router.patch("/{cid}", response_model=CandidateRead)
def update_candidate(
    cid: UUID,
    payload: CandidateUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> CandidateRead:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    changes = payload.model_dump(exclude_unset=True)
    if "email" in changes:
        changes["email"] = str(changes["email"]).strip().lower()
        duplicate = db.scalar(
            select(Candidate).where(
                func.lower(Candidate.email) == changes["email"],
                Candidate.id != candidate.id,
            )
        )
        if duplicate:
            raise HTTPException(status_code=409, detail="A candidate with this email already exists")
    for field, value in changes.items():
        setattr(candidate, field, value)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        constraint_name = getattr(getattr(exc.orig, "diag", None), "constraint_name", None)
        if constraint_name != "ix_candidates_email":
            raise
        raise HTTPException(
            status_code=409,
            detail="A candidate with this email already exists",
        ) from exc
    db.refresh(candidate)
    return CandidateRead.model_validate(candidate)


@router.delete("/{cid}", status_code=status.HTTP_204_NO_CONTENT)
def delete_candidate(
    cid: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> None:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    db.delete(candidate)
    db.commit()


@router.post("/{cid}/resume", response_model=ResumeUploadResponse)
async def upload_resume(
    cid: UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> ResumeUploadResponse:
    candidate = db.get(Candidate, cid)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    _authorize_candidate_view(candidate, user)
    if not file.filename or Path(file.filename).suffix.casefold() != ".pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    content = bytearray()
    while len(content) <= MAX_SIZE:
        chunk = await file.read(min(READ_CHUNK_SIZE, MAX_SIZE + 1 - len(content)))
        if not chunk:
            break
        content.extend(chunk)
    await file.close()
    if len(content) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File too large (max 5MB)")
    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="The uploaded file is not a valid PDF")

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    destination = UPLOAD_DIR / f"{candidate.id}.pdf"
    destination.write_bytes(content)
    candidate.resume_path = destination.name
    db.commit()
    return ResumeUploadResponse(resume_available=True)


@router.get("/{cid}/resume", response_class=FileResponse)
def download_resume(
    cid: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> FileResponse:
    candidate = db.get(Candidate, cid)
    if candidate is None or not candidate.resume_path:
        raise HTTPException(status_code=404, detail="No resume")
    _authorize_candidate_view(candidate, user)
    resume_path = UPLOAD_DIR / f"{candidate.id}.pdf"
    if not resume_path.is_file():
        raise HTTPException(status_code=404, detail="Resume file is missing")
    return FileResponse(
        resume_path,
        media_type="application/pdf",
        filename=f"resume-{candidate.id}.pdf",
    )


@router.post("/{cid}/resume/analyze/{jid}", response_model=ResumeAnalysisResponse)
def analyze_candidate_resume(
    cid: UUID,
    jid: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> ResumeAnalysisResponse:
    candidate = db.get(Candidate, cid)
    job = db.get(JobRequisition, jid)
    if candidate is None or job is None:
        raise HTTPException(status_code=404, detail="Candidate or job not found")
    if not candidate.resume_path:
        raise HTTPException(status_code=404, detail="No resume has been uploaded")

    resume_path = UPLOAD_DIR / f"{candidate.id}.pdf"
    if not resume_path.is_file():
        raise HTTPException(status_code=404, detail="Resume file is missing")
    if resume_path.stat().st_size > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File too large (max 5MB)")

    settings = get_settings()
    try:
        analysis = analyze_resume(
            pdf_bytes=resume_path.read_bytes(),
            candidate_id=candidate.id,
            job_id=job.id,
            job_title=job.title,
            required_skills=job.required_skills,
            preferred_skills=job.preferred_skills,
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            timeout_seconds=settings.OPENAI_TIMEOUT_SECONDS,
        )
    except ResumeDocumentError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except ResumeAnalysisError as exc:
        headers = (
            {"Retry-After": exc.retry_after}
            if exc.retry_after and exc.retry_after.isdecimal()
            else None
        )
        raise HTTPException(
            status_code=exc.status_code,
            detail=exc.detail,
            headers=headers,
        ) from exc

    existing_skills = [
        skill
        for skill in candidate.skills or []
        if not (
            isinstance(skill, dict)
            and str(skill.get("source", "")).casefold() == "resume"
        )
    ]
    resume_skills = [
        {
            "name": skill.name,
            "category": skill.category,
            "source": skill.source,
            "evidence_text": skill.evidence,
            "verification_status": skill.verification_status,
        }
        for skill in analysis.skills
    ]
    candidate.skills = existing_skills + resume_skills
    db.commit()
    return analysis
