"""Structured resume extraction and skill-evidence match schemas."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExtractedResumeSkill(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    category: str | None = Field(default=None, max_length=80)
    evidence: str | None = Field(default=None, max_length=500)


class ResumeSkill(BaseModel):
    name: str
    category: str | None
    source: Literal["Resume"] = "Resume"
    evidence: str | None
    verification_status: Literal["demonstrated", "not_assessed"]


class SkillAssessment(BaseModel):
    skill_name: str
    requirement_type: Literal["required", "preferred"]
    status: Literal["matched", "not_assessed"]
    evidence: str | None
    explanation: str


class ResumeAnalysisJob(BaseModel):
    id: UUID
    title: str


class ResumeAnalysisResponse(BaseModel):
    candidate_id: UUID
    job: ResumeAnalysisJob
    skills: list[ResumeSkill]
    match_score: float | None
    score_label: str
    matched_skills: list[SkillAssessment]
    missing_skills: list[SkillAssessment]
    not_assessed_skills: list[ResumeSkill]
    explanation: str
