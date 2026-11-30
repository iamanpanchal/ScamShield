from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select, func, or_
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.job import JobRequisition, JobStatus
from app.models.user import User

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.get("/")
def list_jobs(q: str | None=None, status: str | None=None, page:int=1, size:int=20, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    stmt = select(JobRequisition)
    if q: stmt = stmt.where(or_(JobRequisition.title.ilike(f"%{q}%"), JobRequisition.description.ilike(f"%{q}%")))
    if status: stmt = stmt.where(JobRequisition.status==status)
    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(stmt.offset((page-1)*size).limit(size)).all()
    return {"items":[j.__dict__ for j in items], "total":total, "page":page, "size":size}

@router.post("/", status_code=201)
def create_job(payload: dict, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    j = JobRequisition(title=payload.get("title",""), department=payload.get("department",""), location=payload.get("location","Remote"), work_mode=payload.get("work_mode","remote"), employment_type=payload.get("employment_type","Full-time"), description=payload.get("description",""), experience_min=payload.get("experience_min"), experience_max=payload.get("experience_max"), salary_min=payload.get("salary_min"), salary_max=payload.get("salary_max"), required_skills=payload.get("required_skills",[]), preferred_skills=payload.get("preferred_skills",[]), deadline=payload.get("deadline"), created_by_id=user.id)
    db.add(j); db.commit(); db.refresh(j)
    return j.__dict__

@router.get("/{jid}")
def get_job(jid: UUID, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    j = db.get(JobRequisition, jid)
    if not j: raise HTTPException(404,"Not found")
    return j.__dict__

@router.patch("/{jid}")
def update_job(jid: UUID, payload: dict, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    j = db.get(JobRequisition, jid)
    if not j: raise HTTPException(404,"Not found")
    for k,v in payload.items():
        if hasattr(j,k): setattr(j,k,v)
    db.commit(); db.refresh(j)
    return j.__dict__

@router.delete("/{jid}", status_code=204)
def delete_job(jid: UUID, db: Session=Depends(get_db), user: User=Depends(get_current_user)):
    j = db.get(JobRequisition, jid)
    if not j: raise HTTPException(404,"Not found")
    db.delete(j); db.commit()
