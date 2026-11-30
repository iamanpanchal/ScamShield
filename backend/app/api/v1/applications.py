from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.application import CandidateApplication, ApplicationStage
from app.models.user import User

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.get("/")
def list_applications(job_id: UUID | None=None, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    stmt = select(CandidateApplication)
    if job_id: stmt = stmt.where(CandidateApplication.job_id==job_id)
    return [a.__dict__ for a in db.scalars(stmt).all()]

@router.post("/", status_code=201)
def create_application(payload: dict, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    existing = db.scalar(select(CandidateApplication).where(CandidateApplication.job_id==payload["job_id"], CandidateApplication.candidate_id==payload["candidate_id"]))
    if existing: raise HTTPException(409, "Application already exists")
    a = CandidateApplication(job_id=payload["job_id"], candidate_id=payload["candidate_id"], stage=payload.get("stage","applied"), notes=payload.get("notes"))
    db.add(a); db.commit(); db.refresh(a)
    return a.__dict__

@router.patch("/{aid}")
def update_application(aid: UUID, payload: dict, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    a = db.get(CandidateApplication, aid)
    if not a: raise HTTPException(404,"Not found")
    if "stage" in payload: a.stage = payload["stage"]
    if "notes" in payload: a.notes = payload["notes"]
    db.commit(); db.refresh(a)
    return a.__dict__
