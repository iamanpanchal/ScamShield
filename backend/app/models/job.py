"""Job requisition ORM model."""

import enum
import uuid

from sqlalchemy import Enum, ForeignKey, String, Text, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.models.base import TimestampMixin


class JobStatus(str, enum.Enum):
    """Lifecycle status for a hiring requisition."""

    DRAFT = "draft"
    OPEN = "open"
    PAUSED = "paused"
    CLOSED = "closed"


class JobRequisition(TimestampMixin, Base):
    """Job opening managed by HR and Recruiters."""

    __tablename__ = "job_requisitions"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("organizations.id", ondelete="SET NULL"),
        nullable=True,
    )
    created_by_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    title: Mapped[str] = mapped_column(String(180), nullable=False)
    department: Mapped[str] = mapped_column(String(120), nullable=False)
    location: Mapped[str] = mapped_column(String(120), nullable=False, default="Remote")
    work_mode: Mapped[str] = mapped_column(String(32), nullable=False, default="remote")
    employment_type: Mapped[str] = mapped_column(String(64), nullable=False, default="Full-time")
    description: Mapped[str] = mapped_column(Text, nullable=False, default="")
    experience_min: Mapped[int | None] = mapped_column(Integer, nullable=True)
    experience_max: Mapped[int | None] = mapped_column(Integer, nullable=True)
    salary_min: Mapped[int | None] = mapped_column(Integer, nullable=True)
    salary_max: Mapped[int | None] = mapped_column(Integer, nullable=True)
    required_skills: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    preferred_skills: Mapped[list] = mapped_column(JSONB, default=list, nullable=False)
    deadline: Mapped[str | None] = mapped_column(String(32), nullable=True)
    status: Mapped[JobStatus] = mapped_column(
        Enum(JobStatus, name="job_status", values_callable=lambda obj: [e.value for e in obj]),
        nullable=False,
        default=JobStatus.DRAFT,
        index=True,
    )

    organization = relationship("Organization", back_populates="jobs")
    created_by = relationship("User", back_populates="created_jobs")
    applications = relationship("CandidateApplication", back_populates="job")
