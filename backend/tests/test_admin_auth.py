from app.core.security import hash_password
from app.models import AdminUser


def test_login_rejects_invalid_credentials(client):
    response = client.post(
        "/api/admin/auth/login",
        json={"username": "missing", "password": "wrong"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"


def test_login_returns_token_for_valid_admin(client, db_session):
    admin = AdminUser(username="admin", password_hash=hash_password("secret"))
    db_session.add(admin)
    db_session.commit()

    response = client.post(
        "/api/admin/auth/login",
        json={"username": "admin", "password": "secret"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["access_token"]
    assert body["token_type"] == "bearer"


def test_me_requires_token(client):
    response = client.get("/api/admin/auth/me")

    assert response.status_code == 401


def test_me_returns_current_admin(client, db_session):
    admin = AdminUser(username="admin", password_hash=hash_password("secret"))
    db_session.add(admin)
    db_session.commit()

    login_response = client.post(
        "/api/admin/auth/login",
        json={"username": "admin", "password": "secret"},
    )
    token = login_response.json()["access_token"]

    response = client.get("/api/admin/auth/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    assert response.json() == {"id": admin.id, "username": "admin"}
