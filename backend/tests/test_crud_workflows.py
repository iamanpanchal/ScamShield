from fastapi.testclient import TestClient


def _token(client: TestClient, role: str, email: str) -> str:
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
    return response.json()["access_token"]


def test_job_candidate_application_crud(client: TestClient) -> None:
    recruiter_token = _token(client, "recruiter", "crud-recruiter@example.com")
    candidate_token = _token(client, "candidate", "crud-candidate@example.com")
    candidate_id = client.post(
        "/api/v1/auth/login",
        json={"email": "crud-candidate@example.com", "password": "StrongPass123!"},
    ).json()["user"]["id"]
    auth = {"Authorization": f"Bearer {recruiter_token}"}

    job = client.post(
        "/api/v1/jobs/",
        headers=auth,
        json={"title": "Platform Engineer", "department": "Engineering"},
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
    application_id = application.json()["id"]

    stage = client.patch(
        f"/api/v1/applications/{application_id}",
        headers=auth,
        json={"stage": "interview"},
    )
    assert stage.status_code == 200
    assert stage.json()["stage"] == "interview"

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


def test_candidate_validation_and_delete(client: TestClient) -> None:
    recruiter_token = _token(client, "recruiter", "candidate-crud@example.com")
    auth = {"Authorization": f"Bearer {recruiter_token}"}

    invalid = client.post(
        "/api/v1/candidates/",
        headers=auth,
        json={"full_name": "", "email": "invalid"},
    )
    assert invalid.status_code == 400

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
