"""Candidate application endpoints."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user, require_roles
from app.models.application import ApplicationStage, CandidateApplication
from app.models.job import JobRequisition, JobStatus
from app.models.user import User, UserRole
from app.schemas.application import ApplicationCreate, ApplicationRead, ApplicationUpdate

router = APIRouter(prefix="/applications", tags=["Applications"])
STAFF_ROLES = (UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN)
STAGE_TRANSITIONS = {
    ApplicationStage.APPLIED: {
        ApplicationStage.AI_SCREENING,
        ApplicationStage.INTERVIEW,
        ApplicationStage.REJECTED,
    },
    ApplicationStage.AI_SCREENING: {
        ApplicationStage.INTERVIEW,
        ApplicationStage.REJECTED,
    },
    ApplicationStage.INTERVIEW: {
        ApplicationStage.OFFER,
        ApplicationStage.REJECTED,
    },
    ApplicationStage.OFFER: {
        ApplicationStage.HIRED,
        ApplicationStage.REJECTED,
    },
    ApplicationStage.HIRED: set(),
    ApplicationStage.REJECTED: set(),
}


@router.get("/", response_model=list[ApplicationRead])
def list_applications(
    job_id: UUID | None = None,
    page: int = Query(default=1, ge=1),
    size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> list[ApplicationRead]:
    stmt = select(CandidateApplication)
    if job_id is not None:
        stmt = stmt.where(CandidateApplication.job_id == job_id)
    if user.role == UserRole.CANDIDATE:
        stmt = stmt.where(CandidateApplication.candidate_id == user.id)
    elif user.role not in STAFF_ROLES:
        raise HTTPException(status_code=403, detail="Role is not authorized")

    applications = db.scalars(
        stmt.order_by(CandidateApplication.created_at.desc())
        .offset((page - 1) * size)
        .limit(size)
    ).all()
    return [ApplicationRead.model_validate(application) for application in applications]


@router.post(
    "/",
    response_model=ApplicationRead,
    status_code=status.HTTP_201_CREATED,
)
def create_application(
    payload: ApplicationCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
) -> ApplicationRead:
    if user.role not in (*STAFF_ROLES, UserRole.CANDIDATE):
        raise HTTPException(status_code=403, detail="Role is not authorized")
    if user.role == UserRole.CANDIDATE and payload.candidate_id != user.id:
        raise HTTPException(status_code=403, detail="You can only apply as yourself")

    job = db.get(JobRequisition, payload.job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    if user.role == UserRole.CANDIDATE and job.status != JobStatus.OPEN:
        raise HTTPException(status_code=409, detail="Applications are only accepted for open jobs")

    candidate = db.get(User, payload.candidate_id)
    if candidate is None or candidate.role != UserRole.CANDIDATE:
        raise HTTPException(status_code=404, detail="Candidate user not found")
    if db.scalar(
        select(CandidateApplication).where(
            CandidateApplication.job_id == payload.job_id,
            CandidateApplication.candidate_id == payload.candidate_id,
        )
    ):
        raise HTTPException(status_code=409, detail="Application already exists")

    application = CandidateApplication(
        job_id=payload.job_id,
        candidate_id=payload.candidate_id,
        stage=ApplicationStage.APPLIED,
        notes=payload.notes,
    )
    db.add(application)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        constraint_name = getattr(getattr(exc.orig, "diag", None), "constraint_name", None)
        if constraint_name != "uq_application_job_candidate":
            raise
        raise HTTPException(status_code=409, detail="Application already exists") from exc
    db.refresh(application)
    return ApplicationRead.model_validate(application)


@router.patch("/{aid}", response_model=ApplicationRead)
def update_application(
    aid: UUID,
    payload: ApplicationUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> ApplicationRead:
    application = db.get(CandidateApplication, aid)
    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")

    if payload.stage is not None and payload.stage != application.stage:
        if payload.stage not in STAGE_TRANSITIONS[application.stage]:
            raise HTTPException(
                status_code=409,
                detail=f"Cannot move an application from '{application.stage.value}' to '{payload.stage.value}'",
            )
        application.stage = payload.stage
    if "notes" in payload.model_fields_set:
        application.notes = payload.notes

    db.commit()
    db.refresh(application)
    return ApplicationRead.model_validate(application)


@router.delete("/{aid}", status_code=status.HTTP_204_NO_CONTENT)
def delete_application(
    aid: UUID,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(*STAFF_ROLES)),
) -> None:
    application = db.get(CandidateApplication, aid)
    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    db.delete(application)
    db.commit()
