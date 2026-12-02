import json
from types import SimpleNamespace
from uuid import uuid4

import pymupdf
import pytest
import openai._exceptions as openai_exceptions
from openai import APITimeoutError, RateLimitError
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api.v1 import candidates as candidate_routes
from app.core.security import hash_password
from app.models.candidate import Candidate
from app.models.job import JobRequisition, JobStatus
from app.models.user import User, UserRole
from app.schemas.resume_analysis import (
    ResumeAnalysisResponse,
    ResumeAnalysisJob,
    ResumeSkill,
    SkillAssessment,
)
from app.services import resume_analysis


def _pdf(text: str) -> bytes:
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), text)
    content = document.tobytes()
    document.close()
    return content


def _token(client: TestClient, role: UserRole, email: str, db: Session) -> str:
    if role == UserRole.CANDIDATE:
        response = client.post(
            "/api/v1/auth/register",
            json={
                "email": email,
                "full_name": "Test User",
                "password": "StrongPass123!",
            },
        )
    else:
        db.add(
            User(
                email=email,
                full_name="Test User",
                hashed_password=hash_password("StrongPass123!"),
                role=role,
                is_active=True,
            )
        )
        db.commit()
        response = client.post(
            "/api/v1/auth/login",
            json={"email": email, "password": "StrongPass123!"},
        )
    assert response.status_code in (200, 201), response.text
    return response.json()["access_token"]


def test_analysis_requires_exact_evidence_and_limits_score_to_required_skills(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeCompletions:
        def create(self, **_: object) -> SimpleNamespace:
            return SimpleNamespace(
                choices=[
                    SimpleNamespace(
                        message=SimpleNamespace(
                            content=json.dumps(
                                {
                                    "skills": [
                                        {
                                            "name": "Python",
                                            "category": "Technical",
                                            "evidence": "Used Python to automate reports.",
                                        },
                                        {"name": "SQL", "category": "Technical", "evidence": None},
                                        {
                                            "name": "Docker",
                                            "category": "Technical",
                                            "evidence": "Docker experience",
                                        },
                                    ]
                                }
                            )
                        )
                    )
                ]
            )

    class FakeOpenAI:
        def __init__(self, **_: object) -> None:
            self.chat = SimpleNamespace(completions=FakeCompletions())

        def __enter__(self):
            return self

        def __exit__(self, *_: object) -> None:
            return None

    monkeypatch.setattr(resume_analysis, "OpenAI", FakeOpenAI)
    result = resume_analysis.analyze_resume(
        pdf_bytes=_pdf("Used Python to automate reports."),
        candidate_id=uuid4(),
        job_id=uuid4(),
        job_title="Data Engineer",
        required_skills=["Python", "SQL", "AWS"],
        preferred_skills=["Docker"],
        api_key="test-key",
        model="test-model",
        timeout_seconds=5,
    )

    assert result.match_score == 33.3
    assert [skill.skill_name for skill in result.matched_skills] == ["Python"]
    assert {skill.skill_name for skill in result.missing_skills} == {"SQL", "AWS", "Docker"}
    assert all(skill.status == "not_assessed" for skill in result.missing_skills)
    assert "not evidence that the candidate lacks" in result.missing_skills[1].explanation
    assert result.skills[1].verification_status == "not_assessed"


def test_analysis_rejects_invalid_pdf_before_calling_provider() -> None:
    with pytest.raises(resume_analysis.ResumeDocumentError):
        resume_analysis.analyze_resume(
            pdf_bytes=b"not a PDF",
            candidate_id=uuid4(),
            job_id=uuid4(),
            job_title="Engineer",
            required_skills=[],
            preferred_skills=[],
            api_key="test-key",
            model="test-model",
            timeout_seconds=5,
        )


def test_analysis_reports_missing_server_key() -> None:
    with pytest.raises(resume_analysis.ResumeAnalysisError) as error:
        resume_analysis.analyze_resume(
            pdf_bytes=_pdf("Resume text."),
            candidate_id=uuid4(),
            job_id=uuid4(),
            job_title="Engineer",
            required_skills=[],
            preferred_skills=[],
            api_key=None,
            model="test-model",
            timeout_seconds=5,
        )

    assert error.value.status_code == 503


@pytest.mark.parametrize(
    ("provider_error", "status_code", "retry_after"),
    [
        (
            RateLimitError(
                "Rate limited",
                response=openai_exceptions.httpx2.Response(
                    429,
                    request=openai_exceptions.httpx2.Request(
                        "POST", "https://api.openai.com/v1/chat/completions"
                    ),
                    headers={"retry-after": "11"},
                ),
                body=None,
            ),
            429,
            "11",
        ),
        (
            APITimeoutError(
                request=openai_exceptions.httpx2.Request(
                    "POST", "https://api.openai.com/v1/chat/completions"
                )
            ),
            503,
            None,
        ),
    ],
)
def test_analysis_maps_provider_rate_limit_and_timeout(
    monkeypatch: pytest.MonkeyPatch,
    provider_error: Exception,
    status_code: int,
    retry_after: str | None,
) -> None:
    class FakeCompletions:
        def create(self, **_: object) -> None:
            raise provider_error

    class FakeOpenAI:
        def __init__(self, **_: object) -> None:
            self.chat = SimpleNamespace(completions=FakeCompletions())

        def __enter__(self):
            return self

        def __exit__(self, *_: object) -> None:
            return None

    monkeypatch.setattr(resume_analysis, "OpenAI", FakeOpenAI)
    with pytest.raises(resume_analysis.ResumeAnalysisError) as error:
        resume_analysis.analyze_resume(
            pdf_bytes=_pdf("Resume text."),
            candidate_id=uuid4(),
            job_id=uuid4(),
            job_title="Engineer",
            required_skills=[],
            preferred_skills=[],
            api_key="test-key",
            model="test-model",
            timeout_seconds=5,
        )

    assert error.value.status_code == status_code
    assert error.value.retry_after == retry_after


def test_analysis_endpoint_is_staff_only_and_preserves_manual_skills(
    client: TestClient,
    db_session: Session,
    tmp_path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    recruiter_token = _token(
        client,
        UserRole.RECRUITER,
        "resume-analysis-recruiter@example.com",
        db_session,
    )
    candidate_token = _token(
        client,
        UserRole.CANDIDATE,
        "resume-analysis-candidate@example.com",
        db_session,
    )
    candidate = Candidate(
        full_name="Resume Candidate",
        email="resume-analysis-profile@example.com",
        skills=[
            {"name": "Manual skill", "source": "Recruiter"},
            {"name": "Old skill", "source": "Resume"},
        ],
        experience=[],
        education=[],
        resume_path="ignored-client-path.pdf",
    )
    job = JobRequisition(
        title="Data Engineer",
        department="Engineering",
        location="Remote",
        work_mode="remote",
        employment_type="Full-time",
        description="",
        required_skills=["Python"],
        preferred_skills=[],
        status=JobStatus.OPEN,
    )
    db_session.add_all([candidate, job])
    db_session.commit()
    (tmp_path / f"{candidate.id}.pdf").write_bytes(_pdf("Used Python."))
    monkeypatch.setattr(candidate_routes, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(
        candidate_routes,
        "get_settings",
        lambda: SimpleNamespace(
            OPENAI_API_KEY="test-key",
            OPENAI_MODEL="test-model",
            OPENAI_TIMEOUT_SECONDS=5,
        ),
    )
    analysis = ResumeAnalysisResponse(
        candidate_id=candidate.id,
        job=ResumeAnalysisJob(id=job.id, title=job.title),
        skills=[
            ResumeSkill(
                name="Python",
                category="Technical",
                evidence="Used Python.",
                verification_status="demonstrated",
            )
        ],
        match_score=100,
        score_label="Required-skill resume evidence coverage",
        matched_skills=[
            SkillAssessment(
                skill_name="Python",
                requirement_type="required",
                status="matched",
                evidence="Used Python.",
                explanation="An exact supporting quotation was found in the resume.",
            )
        ],
        missing_skills=[],
        not_assessed_skills=[],
        explanation="Evidence coverage.",
    )
    monkeypatch.setattr(candidate_routes, "analyze_resume", lambda **_: analysis)
    url = f"/api/v1/candidates/{candidate.id}/resume/analyze/{job.id}"

    assert client.post(url).status_code == 401
    assert client.post(
        url,
        headers={"Authorization": f"Bearer {candidate_token}"},
    ).status_code == 403
    response = client.post(
        url,
        headers={"Authorization": f"Bearer {recruiter_token}"},
    )

    assert response.status_code == 200, response.text
    db_session.refresh(candidate)
    assert candidate.skills == [
        {"name": "Manual skill", "source": "Recruiter"},
        {
            "name": "Python",
            "category": "Technical",
            "source": "Resume",
            "evidence_text": "Used Python.",
            "verification_status": "demonstrated",
        },
    ]

    def rate_limited(**_: object) -> None:
        raise resume_analysis.ResumeAnalysisError(429, "Retry later.", retry_after="11")

    monkeypatch.setattr(candidate_routes, "analyze_resume", rate_limited)
    limited = client.post(url, headers={"Authorization": f"Bearer {recruiter_token}"})
    assert limited.status_code == 429
    assert limited.headers["Retry-After"] == "11"
