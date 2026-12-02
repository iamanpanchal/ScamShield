"""Job requisition request and response schemas."""

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models.job import JobStatus


class JobCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=180)
    department: str = Field(default="", max_length=120)
    location: str = Field(default="Remote", max_length=120)
    work_mode: str = Field(default="remote", max_length=32)
    employment_type: str = Field(default="Full-time", max_length=64)
    description: str = Field(default="", max_length=20000)
    experience_min: int | None = Field(default=None, ge=0)
    experience_max: int | None = Field(default=None, ge=0)
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    required_skills: list[Any] = Field(default_factory=list, max_length=100)
    preferred_skills: list[Any] = Field(default_factory=list, max_length=100)
    deadline: str | None = Field(default=None, max_length=32)
    status: JobStatus = JobStatus.DRAFT

    @model_validator(mode="after")
    def validate_ranges(self) -> "JobCreate":
        if self.experience_min is not None and self.experience_max is not None and self.experience_min > self.experience_max:
            raise ValueError("experience_min cannot exceed experience_max")
        if self.salary_min is not None and self.salary_max is not None and self.salary_min > self.salary_max:
            raise ValueError("salary_min cannot exceed salary_max")
        return self


class JobUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=180)
    department: str | None = Field(default=None, max_length=120)
    location: str | None = Field(default=None, max_length=120)
    work_mode: str | None = Field(default=None, max_length=32)
    employment_type: str | None = Field(default=None, max_length=64)
    description: str | None = Field(default=None, max_length=20000)
    experience_min: int | None = Field(default=None, ge=0)
    experience_max: int | None = Field(default=None, ge=0)
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)
    required_skills: list[Any] | None = Field(default=None, max_length=100)
    preferred_skills: list[Any] | None = Field(default=None, max_length=100)
    deadline: str | None = Field(default=None, max_length=32)
    status: JobStatus | None = None

    @model_validator(mode="after")
    def validate_patch(self) -> "JobUpdate":
        non_nullable = {
            "title", "department", "location", "work_mode", "employment_type",
            "description", "required_skills", "preferred_skills", "status",
        }
        if any(name in self.model_fields_set and getattr(self, name) is None for name in non_nullable):
            raise ValueError("Non-nullable job fields cannot be null")
        values = {name: getattr(self, name) for name in self.model_fields_set}
        experience_min = values.get("experience_min")
        experience_max = values.get("experience_max")
        salary_min = values.get("salary_min")
        salary_max = values.get("salary_max")
        if experience_min is not None and experience_max is not None and experience_min > experience_max:
            raise ValueError("experience_min cannot exceed experience_max")
        if salary_min is not None and salary_max is not None and salary_min > salary_max:
            raise ValueError("salary_min cannot exceed salary_max")
        return self


class JobRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    organization_id: UUID | None
    created_by_id: UUID | None
    title: str
    department: str
    location: str
    work_mode: str
    employment_type: str
    description: str
    experience_min: int | None
    experience_max: int | None
    salary_min: int | None
    salary_max: int | None
    required_skills: list[Any]
    preferred_skills: list[Any]
    deadline: str | None
    status: JobStatus
    created_at: datetime
    updated_at: datetime


class JobListResponse(BaseModel):
    items: list[JobRead]
    total: int
    page: int
    size: int
