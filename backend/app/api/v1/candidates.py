from uuid import UUID
from pathlib import Path
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session
import shutil, os
from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.models.candidate import Candidate, CandidateStatus
from app.models.job import JobRequisition
from app.models.user import User, UserRole

router = APIRouter(prefix="/candidates", tags=["Candidates"])

UPLOAD_DIR = Path("uploads/resumes")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_SIZE = 5 * 1024 * 1024


def _skill_record(raw: object) -> dict:
    """Normalize the existing JSON skill field without adding inferred data."""
    if isinstance(raw, str):
        return {"name": raw, "category": None, "source": "Candidate profile", "evidence": None, "verification_status": "not_assessed"}
    if isinstance(raw, dict) and str(raw.get("name", "")).strip():
        evidence = raw.get("evidence_text") or raw.get("evidence") or raw.get("source_reference")
        return {
            "name": str(raw["name"]).strip(),
            "category": raw.get("category") or raw.get("skill_category"),
            "source": raw.get("source") or "Candidate profile",
            "evidence": evidence,
            "verification_status": raw.get("verification_status") or ("demonstrated" if evidence else "not_assessed"),
        }
    return {}


def _skills(candidate: Candidate) -> list[dict]:
    return [item for item in (_skill_record(raw) for raw in (candidate.skills or [])) if item]


def _authorized_candidate_view(candidate: Candidate, user: User) -> None:
    if user.role == UserRole.CANDIDATE and candidate.email.lower() != user.email.lower():
        raise HTTPException(status_code=403, detail="You can only access your own candidate profile")


def _match(candidate: Candidate, job) -> dict:
    candidate_skills = _skills(candidate)
    indexed = {item["name"].casefold(): item for item in candidate_skills}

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
            rows.append({"skill_name": name, "requirement_type": requirement_type, "status": state, "evidence": evidence, "source": skill.get("source") if skill else None})
        return rows

    required = comparison(job.required_skills, "required")
    preferred = comparison(job.preferred_skills, "preferred")
    return {
        "candidate_id": str(candidate.id), "job": {"id": str(job.id), "title": job.title},
        "required": required,
        "preferred": preferred,
        "methodology": "Comparison uses only skills explicitly recorded on the candidate profile and evidence text stored with those skills. It supports review and is not a hiring decision.",
    }

@router.get("/")
def list_candidates(q: str | None = None, status: str | None = None, page: int = 1, size: int = 20, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    stmt = select(Candidate)
    if q:
        stmt = stmt.where(or_(Candidate.full_name.ilike(f"%{q}%"), Candidate.email.ilike(f"%{q}%")))
    if status:
        stmt = stmt.where(Candidate.status == status)
    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(stmt.offset((page-1)*size).limit(size)).all()
    return {"items": [c.__dict__ for c in items], "total": total, "page": page, "size": size}

@router.post("/", status_code=201)
def create_candidate(payload: dict, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    full_name = str(payload.get("full_name", "")).strip()
    email = str(payload.get("email", "")).lower().strip()
    if not full_name:
        raise HTTPException(400, "Candidate name is required")
    if not email or "@" not in email:
        raise HTTPException(400, "A valid email is required")
    existing = db.scalar(select(Candidate).where(Candidate.email == email))
    if existing:
        raise HTTPException(409, "A candidate with this email already exists")
    c = Candidate(full_name=full_name, email=email, phone=payload.get("phone"), location=payload.get("location"), summary=payload.get("summary"), skills=payload.get("skills",[]), linkedin=payload.get("linkedin"), portfolio=payload.get("portfolio"), created_by=user.id)
    db.add(c); db.commit(); db.refresh(c)
    return c.__dict__

@router.get("/{cid}")
def get_candidate(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    _authorized_candidate_view(c, user)
    return c.__dict__


@router.get("/{cid}/skills")
def get_candidate_skills(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    candidate = db.get(Candidate, cid)
    if not candidate:
        raise HTTPException(404, "Not found")
    _authorized_candidate_view(candidate, user)
    return {"candidate_id": str(candidate.id), "items": _skills(candidate), "total": len(_skills(candidate))}


@router.get("/{cid}/skill-visualization")
def skill_visualization(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    candidate = db.get(Candidate, cid)
    if not candidate:
        raise HTTPException(404, "Not found")
    _authorized_candidate_view(candidate, user)
    skills = _skills(candidate)
    with_evidence = [skill for skill in skills if skill.get("evidence")]
    return {
        "candidate_id": str(candidate.id),
        "summary": {
            "total_skills": len(skills),
            "evidence_available": len(with_evidence),
            "requiring_verification": len([skill for skill in skills if not skill.get("evidence")]),
        },
        "skills": skills,
        "radar_dimensions": [],
        "radar_note": "No evaluation dimensions are shown until documented assessment data is available. Resume and profile skills alone are not scored.",
    }


@router.get("/{cid}/skill-match/{jid}")
def skill_match(cid: UUID, jid: UUID, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    candidate = db.get(Candidate, cid)
    job = db.get(JobRequisition, jid)
    if not candidate or not job:
        raise HTTPException(404, "Candidate or job not found")
    return _match(candidate, job)

@router.patch("/{cid}")
def update_candidate(cid: UUID, payload: dict, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    for k,v in payload.items():
        if hasattr(c,k): setattr(c,k,v)
    db.commit(); db.refresh(c)
    return c.__dict__

@router.delete("/{cid}", status_code=204)
def delete_candidate(cid: UUID, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    c = db.get(Candidate, cid)
    if not c:
        raise HTTPException(404, "Not found")
    db.delete(c)
    db.commit()

@router.post("/{cid}/resume", status_code=200)
async def upload_resume(cid: UUID, file: UploadFile = File(...), db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c: raise HTTPException(404, "Not found")
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are allowed")
    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(413, "File too large (max 5MB)")
    safe = f"{cid}.pdf"
    dest = UPLOAD_DIR / safe
    dest.write_bytes(content)
    c.resume_path = str(dest)
    db.commit(); db.refresh(c)
    return {"resume_path": c.resume_path}

@router.get("/{cid}/resume")
def download_resume(cid: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    c = db.get(Candidate, cid)
    if not c or not c.resume_path: raise HTTPException(404, "No resume")
    p = Path(c.resume_path)
    if not p.exists(): raise HTTPException(404, "File missing")
    return FileResponse(str(p), media_type="application/pdf", filename=f"{c.full_name}.pdf")
