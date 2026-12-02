"""Job requisition endpoints."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.models.job import JobRequisition, JobStatus
from app.models.user import User, UserRole
from app.schemas.job import JobCreate, JobListResponse, JobRead, JobUpdate

router = APIRouter(prefix="/jobs", tags=["Jobs"])
STAFF_ROLES = (UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN)


@router.get("/", response_model=JobListResponse)
def list_jobs(
    q: str | None = Query(default=None, max_length=100),
    job_status: JobStatus | None = Query(default=None, alias="status"),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> JobListResponse:
    stmt = select(JobRequisition)
    if user.role == UserRole.CANDIDATE:
        stmt = stmt.where(JobRequisition.status == JobStatus.OPEN)
    if q:
        stmt = stmt.where(
            or_(
                JobRequisition.title.ilike(f"%{q}%"),
                JobRequisition.description.ilike(f"%{q}%"),
            )
        )
    if job_status is not None:
        stmt = stmt.where(JobRequisition.status == job_status)

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(
        stmt.order_by(JobRequisition.created_at.desc())
        .offset((page - 1) * size)
        .limit(size)
    ).all()
    return JobListResponse(items=items, total=total, page=page, size=size)


@router.post("/", response_model=JobRead, status_code=status.HTTP_201_CREATED)
def create_job(
    payload: JobCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(*STAFF_ROLES)),
) -> JobRead:
    job = JobRequisition(**payload.model_dump(), created_by_id=user.id)
    db.add(job)
    db.commit()
    db.refresh(job)
    return JobRead.model_validate(job)


@router.get("/{jid}", response_model=JobRead)
def get_job(
    jid: UUID,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> JobRead:
    job = db.get(JobRequisition, jid)
    if job is None or (user.role == UserRole.CANDIDATE and job.status != JobStatus.OPEN):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return JobRead.model_validate(job)


@router.patch("/{jid}", response_model=JobRead)
def update_job(
    jid: UUID,
    payload: JobUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> JobRead:
    job = db.get(JobRequisition, jid)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")

    changes = payload.model_dump(exclude_unset=True)
    experience_min = changes.get("experience_min", job.experience_min)
    experience_max = changes.get("experience_max", job.experience_max)
    salary_min = changes.get("salary_min", job.salary_min)
    salary_max = changes.get("salary_max", job.salary_max)
    if experience_min is not None and experience_max is not None and experience_min > experience_max:
        raise HTTPException(status_code=422, detail="experience_min cannot exceed experience_max")
    if salary_min is not None and salary_max is not None and salary_min > salary_max:
        raise HTTPException(status_code=422, detail="salary_min cannot exceed salary_max")

    for field, value in changes.items():
        setattr(job, field, value)
    db.commit()
    db.refresh(job)
    return JobRead.model_validate(job)


@router.delete("/{jid}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(
    jid: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> None:
    job = db.get(JobRequisition, jid)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    db.delete(job)
    db.commit()
