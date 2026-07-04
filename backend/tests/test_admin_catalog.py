from app.core.security import hash_password
from app.models import AdminUser, Application, Category, Tag


def auth_headers(client, db_session):
    admin = AdminUser(username="admin", password_hash=hash_password("secret"))
    db_session.add(admin)
    db_session.commit()
    response = client.post("/api/admin/auth/login", json={"username": "admin", "password": "secret"})
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_admin_applications_require_auth(client):
    response = client.get("/api/admin/applications")

    assert response.status_code == 401


def test_create_application_persists_catalog_fields(client, db_session):
    headers = auth_headers(client, db_session)
    category = Category(name="Writing", code="writing")
    tag = Tag(name="Report", code="report")
    db_session.add_all([category, tag])
    db_session.commit()

    response = client.post(
        "/api/admin/applications",
        headers=headers,
        json={
            "name": "Report Bot",
            "entry_url": "https://ai.example.com/report",
            "description": "Write reports",
            "category_id": category.id,
            "tag_ids": [tag.id],
            "scenario": "weekly report",
            "usage_guide": "Open and paste notes.",
            "status": "draft",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "Report Bot"
    assert body["category"]["id"] == category.id
    assert [item["id"] for item in body["tags"]] == [tag.id]


def test_publishing_application_makes_it_public(client, db_session):
    headers = auth_headers(client, db_session)
    app = Application(name="Draft Bot", entry_url="https://ai.example.com/draft", status="draft")
    db_session.add(app)
    db_session.commit()

    hidden_response = client.get("/api/public/applications")
    assert hidden_response.json()["items"] == []

    response = client.patch(
        f"/api/admin/applications/{app.id}/status",
        headers=headers,
        json={"status": "published"},
    )

    assert response.status_code == 200
    visible_response = client.get("/api/public/applications")
    assert [item["name"] for item in visible_response.json()["items"]] == ["Draft Bot"]


def test_featured_order_changes_public_recommendation_order(client, db_session):
    headers = auth_headers(client, db_session)
    first = Application(name="First", entry_url="https://ai.example.com/first", status="published")
    second = Application(name="Second", entry_url="https://ai.example.com/second", status="published")
    db_session.add_all([first, second])
    db_session.commit()

    client.patch(
        f"/api/admin/applications/{first.id}/featured",
        headers=headers,
        json={"is_featured": True, "featured_order": 2},
    )
    client.patch(
        f"/api/admin/applications/{second.id}/featured",
        headers=headers,
        json={"is_featured": True, "featured_order": 1},
    )

    response = client.get("/api/public/applications", params={"featured": True})

    assert response.status_code == 200
    assert [item["name"] for item in response.json()["items"]] == ["Second", "First"]


def test_category_and_tag_crud(client, db_session):
    headers = auth_headers(client, db_session)

    category_response = client.post(
        "/api/admin/categories",
        headers=headers,
        json={"name": "Writing", "code": "writing", "sort_order": 3, "is_active": True},
    )
    tag_response = client.post(
        "/api/admin/tags",
        headers=headers,
        json={"name": "Report", "code": "report", "color": "#2563eb", "is_active": True},
    )

    assert category_response.status_code == 201
    assert tag_response.status_code == 201
    assert category_response.json()["code"] == "writing"
    assert tag_response.json()["color"] == "#2563eb"
