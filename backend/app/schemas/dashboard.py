"""Dashboard summary response schemas."""

from pydantic import BaseModel

from app.models.user import UserRole


class DashboardMetric(BaseModel):
    label: str
    value: str
    hint: str


class DashboardOverviewResponse(BaseModel):
    role: UserRole
    workspace_title: str
    subtitle: str
    phase_status: str
    metrics: list[DashboardMetric]
    capabilities: list[str]
