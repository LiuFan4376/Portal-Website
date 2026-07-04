from app.models import Application, Category, PortalSettings, Tag


def test_application_defaults():
    app = Application(name="Doc Bot", entry_url="https://ai.example.com/doc")

    assert app.status == "draft"
    assert app.sort_order == 0
    assert app.is_featured is False


def test_portal_settings_defaults():
    settings = PortalSettings()

    assert settings.portal_name == "AI Portal"
    assert settings.background_type == "color"


def test_category_and_tag_flags_default_active():
    category = Category(name="Writing", code="writing")
    tag = Tag(name="Report", code="report")

    assert category.is_active is True
    assert tag.is_active is True
