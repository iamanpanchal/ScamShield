from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api.v1 import candidates as candidate_routes
from app.core.security import hash_password
from app.models.candidate import Candidate
from app.models.user import User, UserRole


def _token(client: TestClient, role: str, email: str, db_session: Session) -> str:
    if role == UserRole.CANDIDATE.value:
        response = client.post(
            "/api/v1/auth/register",
            json={
                "email": email,
                "full_name": email.split("@")[0].title(),
                "password": "StrongPass123!",
                "role": role,
            },
        )
        assert response.status_code == 201, response.text
    else:
        db_session.add(
            User(
                email=email,
                full_name=email.split("@")[0].title(),
                hashed_password=hash_password("StrongPass123!"),
                role=UserRole(role),
                is_active=True,
            )
        )
        db_session.commit()
        response = client.post(
            "/api/v1/auth/login",
            json={"email": email, "password": "StrongPass123!"},
        )
        assert response.status_code == 200, response.text
    return response.json()["access_token"]


def test_job_candidate_application_crud(client: TestClient, db_session: Session) -> None:
    recruiter_token = _token(client, "recruiter", "crud-recruiter@example.com", db_session)
    candidate_token = _token(client, "candidate", "crud-candidate@example.com", db_session)
    candidate_id = client.post(
        "/api/v1/auth/login",
        json={"email": "crud-candidate@example.com", "password": "StrongPass123!"},
    ).json()["user"]["id"]
    auth = {"Authorization": f"Bearer {recruiter_token}"}

    job = client.post(
        "/api/v1/jobs/",
        headers=auth,
        json={"title": "Platform Engineer", "department": "Engineering", "status": "open"},
    )
    assert job.status_code == 201, job.text
    job_id = job.json()["id"]

    searched = client.get("/api/v1/jobs/?q=Platform", headers=auth)
    assert searched.status_code == 200
    assert any(item["id"] == job_id for item in searched.json()["items"])

    application = client.post(
        "/api/v1/applications/",
        headers=auth,
        json={"job_id": job_id, "candidate_id": candidate_id},
    )
    assert application.status_code == 201, application.text
    duplicate = client.post(
        "/api/v1/applications/",
        headers=auth,
        json={"job_id": job_id, "candidate_id": candidate_id},
    )
    assert duplicate.status_code == 409
    application_id = application.json()["id"]

    stage = client.patch(
        f"/api/v1/applications/{application_id}",
        headers=auth,
        json={"stage": "interview"},
    )
    assert stage.status_code == 200
    assert stage.json()["stage"] == "interview"
    invalid_transition = client.patch(
        f"/api/v1/applications/{application_id}",
        headers=auth,
        json={"stage": "applied"},
    )
    assert invalid_transition.status_code == 409

    candidate_list = client.get(
        "/api/v1/applications/",
        headers={"Authorization": f"Bearer {candidate_token}"},
    )
    assert candidate_list.status_code == 200
    assert len(candidate_list.json()) == 1

    assert client.delete(
        f"/api/v1/applications/{application_id}",
        headers=auth,
    ).status_code == 204
    assert client.delete(f"/api/v1/jobs/{job_id}", headers=auth).status_code == 204


def test_candidate_validation_and_delete(client: TestClient, db_session: Session) -> None:
    recruiter_token = _token(client, "recruiter", "candidate-crud@example.com", db_session)
    auth = {"Authorization": f"Bearer {recruiter_token}"}

    invalid = client.post(
        "/api/v1/candidates/",
        headers=auth,
        json={"full_name": "", "email": "invalid"},
    )
    assert invalid.status_code == 422

    created = client.post(
        "/api/v1/candidates/",
        headers=auth,
        json={"full_name": "Test Candidate", "email": "candidate.profile@example.com"},
    )
    assert created.status_code == 201, created.text
    candidate_id = created.json()["id"]

    duplicate = client.post(
        "/api/v1/candidates/",
        headers=auth,
        json={"full_name": "Duplicate", "email": "candidate.profile@example.com"},
    )
    assert duplicate.status_code == 409

    assert client.delete(
        f"/api/v1/candidates/{candidate_id}",
        headers=auth,
    ).status_code == 204


def test_candidate_application_is_self_service_only(
    client: TestClient,
    db_session: Session,
) -> None:
    recruiter_token = _token(client, "recruiter", "self-apply-recruiter@example.com", db_session)
    applicant_token = _token(client, "candidate", "self-applicant@example.com", db_session)
    other_token = _token(client, "candidate", "other-applicant@example.com", db_session)
    own_id = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {applicant_token}"},
    ).json()["id"]
    other_id = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {other_token}"},
    ).json()["id"]
    recruiter_auth = {"Authorization": f"Bearer {recruiter_token}"}
    job = client.post(
        "/api/v1/jobs/",
        headers=recruiter_auth,
        json={"title": "Open Role", "status": "open"},
    )
    assert job.status_code == 201
    application_url = "/api/v1/applications/"
    applicant_auth = {"Authorization": f"Bearer {applicant_token}"}

    forbidden = client.post(
        application_url,
        headers=applicant_auth,
        json={"job_id": job.json()["id"], "candidate_id": other_id},
    )
    assert forbidden.status_code == 403
    created = client.post(
        application_url,
        headers=applicant_auth,
        json={"job_id": job.json()["id"], "candidate_id": own_id},
    )
    assert created.status_code == 201


def test_candidate_profiles_and_resumes_are_private(
    client: TestClient,
    db_session: Session,
    tmp_path,
    monkeypatch,
) -> None:
    recruiter_token = _token(client, "recruiter", "profile-recruiter@example.com", db_session)
    owner_token = _token(client, "candidate", "resume-owner@example.com", db_session)
    other_token = _token(client, "candidate", "resume-other@example.com", db_session)
    recruiter_auth = {"Authorization": f"Bearer {recruiter_token}"}
    owner_auth = {"Authorization": f"Bearer {owner_token}"}
    other_auth = {"Authorization": f"Bearer {other_token}"}

    profile = client.post(
        "/api/v1/candidates/",
        headers=recruiter_auth,
        json={"full_name": "Resume Owner", "email": "resume-owner@example.com"},
    )
    assert profile.status_code == 201
    candidate_id = profile.json()["id"]
    other_profile = Candidate(
        full_name="Resume Other",
        email="resume-other@example.com",
        skills=[],
        experience=[],
        education=[],
    )
    db_session.add(other_profile)
    db_session.commit()
    monkeypatch.setattr(candidate_routes, "UPLOAD_DIR", tmp_path)

    assert client.get("/api/v1/candidates/", headers=owner_auth).status_code == 403
    assert client.get(f"/api/v1/candidates/{other_profile.id}", headers=owner_auth).status_code == 403
    invalid_pdf = client.post(
        f"/api/v1/candidates/{candidate_id}/resume",
        headers=owner_auth,
        files={"file": ("resume.pdf", b"not a pdf", "application/pdf")},
    )
    assert invalid_pdf.status_code == 400
    oversized = client.post(
        f"/api/v1/candidates/{candidate_id}/resume",
        headers=owner_auth,
        files={"file": ("resume.pdf", b"%PDF-" + b"x" * (5 * 1024 * 1024), "application/pdf")},
    )
    assert oversized.status_code == 413
    uploaded = client.post(
        f"/api/v1/candidates/{candidate_id}/resume",
        headers=owner_auth,
        files={"file": ("..\\..\\outside.pdf", b"%PDF-1.4\n%%EOF", "application/pdf")},
    )
    assert uploaded.status_code == 200
    assert (tmp_path / f"{candidate_id}.pdf").is_file()
    assert client.get(f"/api/v1/candidates/{candidate_id}/resume", headers=owner_auth).status_code == 200

    other_upload = client.post(
        f"/api/v1/candidates/{other_profile.id}/resume",
        headers=recruiter_auth,
        files={"file": ("resume.pdf", b"%PDF-1.4\n%%EOF", "application/pdf")},
    )
    assert other_upload.status_code == 200
    assert client.get(
        f"/api/v1/candidates/{other_profile.id}/resume",
        headers=owner_auth,
    ).status_code == 403
