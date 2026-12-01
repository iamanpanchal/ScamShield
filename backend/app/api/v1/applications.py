from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.models.application import CandidateApplication, ApplicationStage
from app.models.job import JobRequisition
from app.models.user import User, UserRole

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.get("/")
def list_applications(job_id: UUID | None=None, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    stmt = select(CandidateApplication)
    if job_id: stmt = stmt.where(CandidateApplication.job_id==job_id)
    if user.role == UserRole.CANDIDATE:
        stmt = stmt.where(CandidateApplication.candidate_id == user.id)
    return [a.__dict__ for a in db.scalars(stmt).all()]

@router.post("/", status_code=201)
def create_application(payload: dict, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    try:
        job_id = UUID(str(payload["job_id"]))
        candidate_id = UUID(str(payload["candidate_id"]))
    except (KeyError, ValueError, TypeError):
        raise HTTPException(400, "Valid job_id and candidate_id are required")
    if db.get(JobRequisition, job_id) is None:
        raise HTTPException(404, "Job not found")
    if db.get(User, candidate_id) is None:
        raise HTTPException(404, "Candidate user not found")
    existing = db.scalar(select(CandidateApplication).where(CandidateApplication.job_id==job_id, CandidateApplication.candidate_id==candidate_id))
    if existing: raise HTTPException(409, "Application already exists")
    a = CandidateApplication(job_id=job_id, candidate_id=candidate_id, stage=payload.get("stage","applied"), notes=payload.get("notes"))
    db.add(a); db.commit(); db.refresh(a)
    return a.__dict__

@router.patch("/{aid}")
def update_application(aid: UUID, payload: dict, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    a = db.get(CandidateApplication, aid)
    if not a: raise HTTPException(404,"Not found")
    if "stage" in payload: a.stage = payload["stage"]
    if "notes" in payload: a.notes = payload["notes"]
    db.commit(); db.refresh(a)
    return a.__dict__

@router.delete("/{aid}", status_code=204)
def delete_application(aid: UUID, db: Session = Depends(get_db), user: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN))):
    a = db.get(CandidateApplication, aid)
    if not a:
        raise HTTPException(404, "Not found")
    db.delete(a)
    db.commit()
