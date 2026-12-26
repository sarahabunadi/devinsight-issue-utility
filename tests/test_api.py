from fastapi.testclient import TestClient

from app.main import app
from app.security import create_access_token

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_auth_required_for_me():
    response = client.get("/me")
    assert response.status_code == 401


def test_register_forces_member_role():
    response = client.post(
        "/auth/register",
        json={"email": "user@example.com", "password": "strong-password", "role": "admin"},
    )
    assert response.status_code == 201
    assert response.json()["role"] == "member"


def test_admin_endpoint_forbids_member():
    token = create_access_token("u1", "member")
    response = client.get("/admin/summary", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 403


def test_issue_update_ownership_and_validation():
    token = create_access_token("u1", "member")
    headers = {"Authorization": f"Bearer {token}"}

    denied = client.post("/issues/1/update", json={"owner_id": "u2", "title": "fix"}, headers=headers)
    assert denied.status_code == 403

    allowed = client.post("/issues/1/update", json={"owner_id": "u1", "title": "fix"}, headers=headers)
    assert allowed.status_code == 200
    assert allowed.json()["title"] == "fix"

    invalid = client.post("/issues/1/update", json={}, headers=headers)
    assert invalid.status_code == 422
