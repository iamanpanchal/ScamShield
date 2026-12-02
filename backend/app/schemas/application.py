"""Application request and response schemas."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.models.application import ApplicationStage


class ApplicationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    job_id: UUID
    candidate_id: UUID
    notes: str | None = Field(default=None, max_length=10000)


class ApplicationUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    stage: ApplicationStage | None = None
    notes: str | None = Field(default=None, max_length=10000)

    @model_validator(mode="after")
    def validate_stage(self) -> "ApplicationUpdate":
        if "stage" in self.model_fields_set and self.stage is None:
            raise ValueError("stage cannot be null")
        return self


class ApplicationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    job_id: UUID
    candidate_id: UUID
    stage: ApplicationStage
    match_score: float | None
    notes: str | None
    created_at: datetime
    updated_at: datetime
