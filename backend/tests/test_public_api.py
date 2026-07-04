from app.models import Application, Category, PortalSettings, Tag


def test_public_applications_only_returns_published_apps(client, db_session):
    published = Application(name="Report Bot", entry_url="https://ai.example.com/report", status="published")
    draft = Application(name="Draft Bot", entry_url="https://ai.example.com/draft", status="draft")
    db_session.add_all([published, draft])
    db_session.commit()

    response = client.get("/api/public/applications")

    assert response.status_code == 200
    names = [item["name"] for item in response.json()["items"]]
    assert names == ["Report Bot"]


def test_public_applications_filters_by_keyword(client, db_session):
    report = Application(
        name="Report Bot",
        description="Generate weekly reports",
        entry_url="https://ai.example.com/report",
        scenario="write weekly summary",
        status="published",
    )
    coding = Application(
        name="Code Helper",
        description="Review code",
        entry_url="https://ai.example.com/code",
        scenario="engineering",
        status="published",
    )
    db_session.add_all([report, coding])
    db_session.commit()

    response = client.get("/api/public/applications", params={"keyword": "weekly"})

    assert response.status_code == 200
    names = [item["name"] for item in response.json()["items"]]
    assert names == ["Report Bot"]


def test_public_applications_filters_by_category_and_featured(client, db_session):
    writing = Category(name="Writing", code="writing")
    data = Category(name="Data", code="data")
    featured = Application(
        name="Featured Writer",
        entry_url="https://ai.example.com/writer",
        category=writing,
        status="published",
        is_featured=True,
    )
    other = Application(
        name="Data Bot",
        entry_url="https://ai.example.com/data",
        category=data,
        status="published",
        is_featured=True,
    )
    db_session.add_all([writing, data, featured, other])
    db_session.commit()

    response = client.get(
        "/api/public/applications",
        params={"category_id": writing.id, "featured": True},
    )

    assert response.status_code == 200
    names = [item["name"] for item in response.json()["items"]]
    assert names == ["Featured Writer"]


def test_public_categories_only_returns_active_categories(client, db_session):
    active = Category(name="Writing", code="writing", sort_order=1, is_active=True)
    inactive = Category(name="Hidden", code="hidden", sort_order=2, is_active=False)
    db_session.add_all([active, inactive])
    db_session.commit()

    response = client.get("/api/public/categories")

    assert response.status_code == 200
    assert response.json() == [{"id": active.id, "name": "Writing", "code": "writing", "sort_order": 1}]


def test_public_tags_only_returns_active_tags(client, db_session):
    active = Tag(name="Report", code="report", color="#2563eb", is_active=True)
    inactive = Tag(name="Hidden", code="hidden", is_active=False)
    db_session.add_all([active, inactive])
    db_session.commit()

    response = client.get("/api/public/tags")

    assert response.status_code == 200
    assert response.json() == [{"id": active.id, "name": "Report", "code": "report", "color": "#2563eb"}]


def test_public_settings_returns_default_when_missing(client):
    response = client.get("/api/public/settings")

    assert response.status_code == 200
    body = response.json()
    assert body["portal_name"] == "AI Portal"
    assert body["background_type"] == "color"


def test_public_settings_returns_saved_branding(client, db_session):
    db_session.add(
        PortalSettings(
            portal_name="Internal AI Hub",
            logo_url="/uploads/branding/logo.png",
            background_type="image",
            background_image_url="/uploads/branding/bg.png",
        )
    )
    db_session.commit()

    response = client.get("/api/public/settings")

    assert response.status_code == 200
    body = response.json()
    assert body["portal_name"] == "Internal AI Hub"
    assert body["logo_url"] == "/uploads/branding/logo.png"


def test_public_application_detail_hides_drafts(client, db_session):
    draft = Application(name="Draft Bot", entry_url="https://ai.example.com/draft", status="draft")
    db_session.add(draft)
    db_session.commit()

    response = client.get(f"/api/public/applications/{draft.id}")

    assert response.status_code == 404
