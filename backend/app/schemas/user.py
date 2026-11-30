"""User schemas."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.user import UserRole


class UserPublic(BaseModel):
    """Public representation of a user account (never exposes password hash)."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool
    is_verified: bool
    organization_id: UUID | None = None
    created_at: datetime


class RoleUpdateRequest(BaseModel):
    """Admin-only payload to update a user's RBAC role."""

    role: UserRole = Field(..., description="Target role assigned by administrator")
