from pathlib import Path

from app.core.config import get_settings
from app.core.security import hash_password
from app.models import AdminUser


def auth_headers(client, db_session):
    admin = AdminUser(username="admin", password_hash=hash_password("secret"))
    db_session.add(admin)
    db_session.commit()
    response = client.post("/api/admin/auth/login", json={"username": "admin", "password": "secret"})
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_update_portal_settings_changes_public_settings(client, db_session):
    headers = auth_headers(client, db_session)

    response = client.put(
        "/api/admin/settings",
        headers=headers,
        json={
            "portal_name": "Internal AI Hub",
            "logo_url": "/uploads/branding/logo.png",
            "background_type": "image",
            "background_image_url": "/uploads/branding/bg.png",
            "background_color": None,
        },
    )

    assert response.status_code == 200
    public_response = client.get("/api/public/settings")
    assert public_response.json()["portal_name"] == "Internal AI Hub"
    assert public_response.json()["background_type"] == "image"


def test_branding_upload_rejects_text_file(client, db_session):
    headers = auth_headers(client, db_session)

    response = client.post(
        "/api/admin/uploads/branding",
        headers=headers,
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Unsupported file type"


def test_branding_upload_saves_image(client, db_session, tmp_path, monkeypatch):
    headers = auth_headers(client, db_session)
    get_settings().upload_dir = str(tmp_path)

    response = client.post(
        "/api/admin/uploads/branding",
        headers=headers,
        files={"file": ("logo.png", b"fake-png", "image/png")},
    )

    assert response.status_code == 200
    url = response.json()["url"]
    assert url.startswith("/uploads/branding/")
    assert (Path(tmp_path) / "branding" / Path(url).name).exists()
