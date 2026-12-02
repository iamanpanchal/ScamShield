"""ORM model exports for SQLAlchemy and Alembic metadata discovery."""

from app.core.database import Base
from app.models.application import ApplicationStage, CandidateApplication
from app.models.audit_log import AuditLog
from app.models.job import JobRequisition, JobStatus
from app.models.organization import Organization
from app.models.user import User, UserRole
from app.models.candidate import Candidate, CandidateStatus

from app.models.research import ResearchResult, ResearchSource, ResearchTask, WebDataUsage

__all__ = [
    "Base",
    "Organization",
    "User",
    "UserRole",
    "JobRequisition",
    "JobStatus",
    "Candidate",
    "CandidateStatus",
    "CandidateApplication",
    "ApplicationStage",
    "AuditLog",
    "ResearchTask",
    "ResearchSource",
    "ResearchResult",
    "WebDataUsage",
]
