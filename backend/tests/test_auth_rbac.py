"""Authentication and role-based access control (RBAC) tests."""

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User, UserRole


def _register_and_get_token(
    client: TestClient,
    email: str,
    full_name: str,
    role: str,
    password: str = "StrongPass123!",
    db_session: Session | None = None,
) -> tuple[str, dict]:
    if role == UserRole.CANDIDATE.value:
        resp = client.post(
            "/api/v1/auth/register",
            json={
                "email": email,
                "full_name": full_name,
                "password": password,
                "role": role,
            },
        )
        assert resp.status_code == 201, resp.text
        data = resp.json()
    else:
        assert db_session is not None
        db_session.add(
            User(
                email=email,
                full_name=full_name,
                hashed_password=hash_password(password),
                role=UserRole(role),
                is_active=True,
                is_verified=True,
            )
        )
        db_session.commit()
        resp = client.post("/api/v1/auth/login", json={"email": email, "password": password})
        assert resp.status_code == 200, resp.text
        data = resp.json()
    return data["access_token"], data


def test_register_login_refresh_and_me(client: TestClient) -> None:
    token, reg_data = _register_and_get_token(
        client,
        email="recruiter@recruitx.ai",
        full_name="Ava Recruiter",
        role="candidate",
    )
    assert reg_data["user"]["role"] == "candidate"

    # Duplicate registration fails with 409
    dup = client.post(
        "/api/v1/auth/register",
        json={
            "email": "recruiter@recruitx.ai",
            "full_name": "Ava Recruiter",
            "password": "StrongPass123!",
            "role": "candidate",
        },
    )
    assert dup.status_code == 409

    # Login succeeds
    login_resp = client.post(
        "/api/v1/auth/login",
        json={"email": "recruiter@recruitx.ai", "password": "StrongPass123!"},
    )
    assert login_resp.status_code == 200
    refresh_tok = login_resp.json()["refresh_token"]

    # /me returns user profile
    me_resp = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert me_resp.status_code == 200
    assert me_resp.json()["email"] == "recruiter@recruitx.ai"

    # Refresh token issues new token pair
    refresh_resp = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": refresh_tok},
    )
    assert refresh_resp.status_code == 200
    assert "access_token" in refresh_resp.json()
    assert client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": refresh_tok},
    ).status_code == 401
    assert client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    ).status_code == 401


def test_admin_self_registration_blocked(client: TestClient) -> None:
    resp = client.post(
        "/api/v1/auth/register",
        json={
            "email": "attacker@example.com",
            "full_name": "Not Allowed",
            "password": "StrongPass123!",
            "role": "admin",
        },
    )
    assert resp.status_code == 403
    staff_resp = client.post(
        "/api/v1/auth/register",
        json={
            "email": "self-selected-recruiter@example.com",
            "full_name": "Not a Recruiter",
            "password": "StrongPass123!",
            "role": "recruiter",
        },
    )
    assert staff_resp.status_code == 403


def test_registration_validation_uses_safe_error_shape(client: TestClient) -> None:
    password = "x" * 73
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "not-an-email",
            "full_name": "Test User",
            "password": password,
        },
    )
    assert response.status_code == 422
    body = response.json()
    assert body["detail"] == "Request validation failed"
    assert isinstance(body["errors"], list)
    assert password not in response.text


def test_rbac_dashboard_access_matrix(client: TestClient, db_session: Session) -> None:
    candidate_tok, _ = _register_and_get_token(
        client, "cand@recruitx.ai", "Carl Candidate", "candidate"
    )
    recruiter_tok, _ = _register_and_get_token(
        client, "rec@recruitx.ai", "Rita Recruiter", "recruiter", db_session=db_session
    )
    hr_tok, _ = _register_and_get_token(
        client, "hr@recruitx.ai", "Harper HR", "hr", db_session=db_session
    )

    # Provision admin directly in isolated test DB
    admin_user = User(
        email="admin@recruitx.ai",
        full_name="Alex Admin",
        hashed_password=hash_password("AdminPass123!"),
        role=UserRole.ADMIN,
        is_active=True,
        is_verified=True,
    )
    db_session.add(admin_user)
    db_session.commit()
    admin_login = client.post(
        "/api/v1/auth/login",
        json={"email": "admin@recruitx.ai", "password": "AdminPass123!"},
    )
    assert admin_login.status_code == 200
    admin_tok = admin_login.json()["access_token"]

    # Unauthenticated access is denied
    assert client.get("/api/v1/dashboards/hr").status_code == 401

    # Candidate can access candidate dashboard only
    assert client.get("/api/v1/dashboards/candidate", headers={"Authorization": f"Bearer {candidate_tok}"}).status_code == 200
    assert client.get("/api/v1/dashboards/recruiter", headers={"Authorization": f"Bearer {candidate_tok}"}).status_code == 403
    assert client.get("/api/v1/dashboards/hr", headers={"Authorization": f"Bearer {candidate_tok}"}).status_code == 403
    assert client.get("/api/v1/dashboards/admin", headers={"Authorization": f"Bearer {candidate_tok}"}).status_code == 403

    # Recruiter can access recruiter dashboard, not HR or Admin
    assert client.get("/api/v1/dashboards/recruiter", headers={"Authorization": f"Bearer {recruiter_tok}"}).status_code == 200
    assert client.get("/api/v1/dashboards/hr", headers={"Authorization": f"Bearer {recruiter_tok}"}).status_code == 403
    assert client.get("/api/v1/dashboards/admin", headers={"Authorization": f"Bearer {recruiter_tok}"}).status_code == 403

    # HR can access HR and Recruiter dashboards, not Admin
    assert client.get("/api/v1/dashboards/hr", headers={"Authorization": f"Bearer {hr_tok}"}).status_code == 200
    assert client.get("/api/v1/dashboards/recruiter", headers={"Authorization": f"Bearer {hr_tok}"}).status_code == 200
    assert client.get("/api/v1/dashboards/admin", headers={"Authorization": f"Bearer {hr_tok}"}).status_code == 403

    # Admin can access all dashboards and user management
    for path in ("hr", "recruiter", "candidate", "admin"):
        assert client.get(
            f"/api/v1/dashboards/{path}",
            headers={"Authorization": f"Bearer {admin_tok}"},
        ).status_code == 200

    users_resp = client.get("/api/v1/users", headers={"Authorization": f"Bearer {admin_tok}"})
    assert users_resp.status_code == 200
    assert len(users_resp.json()) == 4
