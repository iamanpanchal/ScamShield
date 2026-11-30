"""Authentication request and response schemas."""

from pydantic import BaseModel, EmailStr, Field

from app.models.user import UserRole
from app.schemas.user import UserPublic


class RegisterRequest(BaseModel):
    """Account registration payload."""

    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=160)
    password: str = Field(..., min_length=8, max_length=128)
    role: UserRole = Field(default=UserRole.CANDIDATE)


class LoginRequest(BaseModel):
    """Credentials login payload."""

    email: EmailStr
    password: str = Field(..., min_length=1, max_length=128)


class RefreshRequest(BaseModel):
    """Refresh token rotation payload."""

    refresh_token: str = Field(..., min_length=10)


class TokenResponse(BaseModel):
    """JWT pair plus authenticated user profile."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserPublic
