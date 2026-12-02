"""Authentication request and response schemas."""

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

from app.models.user import UserRole
from app.schemas.user import UserPublic


class RegisterRequest(BaseModel):
    """Account registration payload."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=160)
    password: str = Field(..., min_length=8, max_length=128)
    role: UserRole = Field(default=UserRole.CANDIDATE)

    @field_validator("password")
    @classmethod
    def validate_bcrypt_password_length(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be at most 72 UTF-8 bytes")
        return value


class LoginRequest(BaseModel):
    """Credentials login payload."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    email: EmailStr
    password: str = Field(..., min_length=1, max_length=128)

    @field_validator("password")
    @classmethod
    def validate_bcrypt_password_length(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be at most 72 UTF-8 bytes")
        return value


class RefreshRequest(BaseModel):
    """Refresh token rotation payload."""

    model_config = ConfigDict(extra="forbid")

    refresh_token: str = Field(..., min_length=10)


class TokenResponse(BaseModel):
    """JWT pair plus authenticated user profile."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserPublic
