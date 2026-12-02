"""Candidate profile request and response schemas."""

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from app.models.candidate import CandidateStatus


class CandidateCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    full_name: str = Field(min_length=2, max_length=160)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=40)
    location: str | None = Field(default=None, max_length=160)
    summary: str | None = Field(default=None, max_length=10000)
    skills: list[Any] = Field(default_factory=list, max_length=100)
    experience: list[Any] = Field(default_factory=list, max_length=100)
    education: list[Any] = Field(default_factory=list, max_length=100)
    linkedin: str | None = Field(default=None, max_length=255)
    portfolio: str | None = Field(default=None, max_length=255)
    status: CandidateStatus = CandidateStatus.NEW


class CandidateUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    full_name: str | None = Field(default=None, min_length=2, max_length=160)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=40)
    location: str | None = Field(default=None, max_length=160)
    summary: str | None = Field(default=None, max_length=10000)
    skills: list[Any] | None = Field(default=None, max_length=100)
    experience: list[Any] | None = Field(default=None, max_length=100)
    education: list[Any] | None = Field(default=None, max_length=100)
    linkedin: str | None = Field(default=None, max_length=255)
    portfolio: str | None = Field(default=None, max_length=255)
    status: CandidateStatus | None = None

    @model_validator(mode="after")
    def validate_non_nullable_fields(self) -> "CandidateUpdate":
        non_nullable = {"full_name", "email", "skills", "experience", "education", "status"}
        if any(name in self.model_fields_set and getattr(self, name) is None for name in non_nullable):
            raise ValueError("Non-nullable candidate fields cannot be null")
        return self


class CandidateRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    full_name: str
    email: EmailStr
    phone: str | None
    location: str | None
    summary: str | None
    skills: list[Any]
    experience: list[Any]
    education: list[Any]
    linkedin: str | None
    portfolio: str | None
    status: CandidateStatus
    resume_available: bool
    organization_id: UUID | None
    created_by: UUID | None
    created_at: datetime
    updated_at: datetime


class CandidateListResponse(BaseModel):
    items: list[CandidateRead]
    total: int
    page: int
    size: int


class CandidateSkillsResponse(BaseModel):
    candidate_id: UUID
    items: list[dict[str, Any]]
    total: int


class SkillVisualizationResponse(BaseModel):
    candidate_id: UUID
    summary: dict[str, int]
    skills: list[dict[str, Any]]
    radar_dimensions: list[str]
    radar_note: str


class SkillMatchRow(BaseModel):
    skill_name: str
    requirement_type: str
    status: str
    evidence: str | None
    source: str | None


class CandidateSkillMatchResponse(BaseModel):
    candidate_id: UUID
    job: dict[str, UUID | str]
    required: list[SkillMatchRow]
    preferred: list[SkillMatchRow]
    methodology: str


class ResumeUploadResponse(BaseModel):
    resume_available: bool
