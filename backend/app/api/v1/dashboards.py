"""Role-gated dashboard overview endpoints for Phase 1 layouts."""

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import require_roles
from app.models.application import CandidateApplication
from app.models.audit_log import AuditLog
from app.models.job import JobRequisition, JobStatus
from app.models.user import User, UserRole
from app.schemas.dashboard import DashboardMetric, DashboardOverviewResponse

router = APIRouter(prefix="/dashboards", tags=["Dashboards"])


@router.get("/hr", response_model=DashboardOverviewResponse)
def hr_dashboard(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.HR, UserRole.ADMIN)),
) -> DashboardOverviewResponse:
    total_jobs = db.scalar(select(func.count(JobRequisition.id))) or 0
    open_jobs = (
        db.scalar(
            select(func.count(JobRequisition.id)).where(JobRequisition.status == JobStatus.OPEN)
        )
        or 0
    )
    total_apps = db.scalar(select(func.count(CandidateApplication.id))) or 0

    return DashboardOverviewResponse(
        role=UserRole.HR,
        workspace_title="HR Command Center",
        subtitle="Workforce planning, requisition approvals, and hiring governance.",
        phase_status="Phase 1 Foundation Ready",
        metrics=[
            DashboardMetric(label="Total Requisitions", value=str(total_jobs), hint="PostgreSQL live count"),
            DashboardMetric(label="Open Roles", value=str(open_jobs), hint="Approved & active"),
            DashboardMetric(label="Active Candidates", value=str(total_apps), hint="Across pipelines"),
            DashboardMetric(label="AI Agent Workflows", value="Scaffolded", hint="Phase 2 activation"),
        ],
        capabilities=[
            "Requisition creation & headcount approvals (Phase 2)",
            "Offer & compensation governance tracking",
            "Departmental diversity & SLA compliance monitoring",
        ],
    )


@router.get("/recruiter", response_model=DashboardOverviewResponse)
def recruiter_dashboard(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.RECRUITER, UserRole.HR, UserRole.ADMIN)),
) -> DashboardOverviewResponse:
    open_jobs = (
        db.scalar(
            select(func.count(JobRequisition.id)).where(JobRequisition.status == JobStatus.OPEN)
        )
        or 0
    )
    total_apps = db.scalar(select(func.count(CandidateApplication.id))) or 0

    return DashboardOverviewResponse(
        role=UserRole.RECRUITER,
        workspace_title="Recruiter Pipeline Hub",
        subtitle="Autonomous candidate sourcing, AI screening, and interview orchestration.",
        phase_status="Phase 1 Foundation Ready",
        metrics=[
            DashboardMetric(label="Assigned Open Roles", value=str(open_jobs), hint="Active pipelines"),
            DashboardMetric(label="Applications Tracked", value=str(total_apps), hint="Live DB records"),
            DashboardMetric(label="AI Screening Queue", value="Standby", hint="Agent slot ready"),
            DashboardMetric(label="Interview Velocity", value="Phase 2", hint="Scheduling agent next"),
        ],
        capabilities=[
            "Multi-agent candidate sourcing & ranking",
            "Automated resume parsing & rubric shortlisting",
            "Interview orchestration & candidate handoffs",
        ],
    )


@router.get("/candidate", response_model=DashboardOverviewResponse)
def candidate_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.CANDIDATE, UserRole.ADMIN)),
) -> DashboardOverviewResponse:
    my_apps = (
        db.scalar(
            select(func.count(CandidateApplication.id)).where(
                CandidateApplication.candidate_id == current_user.id
            )
        )
        or 0
    )
    open_jobs = (
        db.scalar(
            select(func.count(JobRequisition.id)).where(JobRequisition.status == JobStatus.OPEN)
        )
        or 0
    )

    return DashboardOverviewResponse(
        role=UserRole.CANDIDATE,
        workspace_title="Candidate Portal",
        subtitle="Track applications, prepare for AI interviews, and manage your career profile.",
        phase_status="Phase 1 Foundation Ready",
        metrics=[
            DashboardMetric(label="My Applications", value=str(my_apps), hint="Tracked in PostgreSQL"),
            DashboardMetric(label="Open Opportunities", value=str(open_jobs), hint="Available roles"),
            DashboardMetric(label="Upcoming Interviews", value="0", hint="AI & live sessions"),
            DashboardMetric(label="Profile Status", value="Active", hint="Verified session"),
        ],
        capabilities=[
            "Real-time application stage transparency",
            "Interactive AI screening & voice/chat interviews (Phase 2)",
            "Instant interview scheduling & status updates",
        ],
    )


@router.get("/admin", response_model=DashboardOverviewResponse)
def admin_dashboard(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.ADMIN)),
) -> DashboardOverviewResponse:
    total_users = db.scalar(select(func.count(User.id))) or 0
    audit_events = db.scalar(select(func.count(AuditLog.id))) or 0

    return DashboardOverviewResponse(
        role=UserRole.ADMIN,
        workspace_title="Platform Admin Console",
        subtitle="System security, RBAC governance, PostgreSQL telemetry, and AI agent oversight.",
        phase_status="Phase 1 Foundation Ready",
        metrics=[
            DashboardMetric(label="Registered Users", value=str(total_users), hint="All RBAC roles"),
            DashboardMetric(label="Audit Log Events", value=str(audit_events), hint="Immutable ledger"),
            DashboardMetric(label="PostgreSQL Status", value="Connected", hint="recruitx_db"),
            DashboardMetric(label="Agent Modules", value="10 Packages", hint="ai_agents/ ready"),
        ],
        capabilities=[
            "Role-based access control & user provisioning",
            "Security audit logs & authentication telemetry",
            "AI agent fleet configuration & guardrails (Phase 2)",
        ],
    )
