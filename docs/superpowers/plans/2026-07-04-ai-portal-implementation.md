# AI Portal Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a desktop-first internal AI application portal with a Vue frontend, FastAPI backend, MySQL persistence, admin-managed catalog data, recommendations, and branding settings.

**Architecture:** Use a standard frontend/backend split. FastAPI owns authentication, catalog APIs, admin CRUD, uploads, and MySQL access; Vue owns the public portal, local favorites, and admin console. The public API returns only published data, while admin APIs require JWT authentication.

**Tech Stack:** Vue 3, Vite, TypeScript, Pinia, Vue Router, Axios, Vitest, Playwright, FastAPI, SQLAlchemy 2.x, Alembic, Pydantic Settings, PyMySQL, Pytest, MySQL 8, Nginx.

---

## File Structure

Create these top-level areas:

- `backend/`: FastAPI service, SQLAlchemy models, Alembic migrations, API routers, tests, upload storage.
- `frontend/`: Vue 3 app with public portal routes and admin routes.
- `deploy/`: Docker Compose, Nginx example, environment templates.
- `docs/`: design and implementation documentation.

Backend responsibilities:

- `backend/app/main.py`: FastAPI app factory, CORS, static upload mount, router registration.
- `backend/app/core/config.py`: environment-driven settings.
- `backend/app/core/security.py`: password hashing, JWT creation and verification.
- `backend/app/db/session.py`: SQLAlchemy engine and session dependency.
- `backend/app/models/*.py`: SQLAlchemy tables.
- `backend/app/schemas/*.py`: Pydantic request and response contracts.
- `backend/app/routers/public.py`: public catalog/settings APIs.
- `backend/app/routers/admin_auth.py`: admin login/me/logout.
- `backend/app/routers/admin_catalog.py`: applications, categories, tags, recommendations.
- `backend/app/routers/admin_settings.py`: portal settings and branding uploads.
- `backend/tests/`: pytest coverage.

Frontend responsibilities:

- `frontend/src/main.ts`: Vue app bootstrap.
- `frontend/src/router/index.ts`: public and admin routes with auth guard.
- `frontend/src/api/http.ts`: Axios client and auth header injection.
- `frontend/src/api/*.ts`: typed API wrappers.
- `frontend/src/stores/*.ts`: portal settings, favorites, admin auth.
- `frontend/src/views/portal/PortalHome.vue`: desktop portal workspace.
- `frontend/src/components/portal/*.vue`: category rail, search bar, app cards, detail drawer.
- `frontend/src/views/admin/*.vue`: login, layout, applications, categories, tags, recommendations, settings.
- `frontend/src/components/admin/*.vue`: reusable admin table/form/upload controls.
- `frontend/tests/`: Vitest component/unit tests and Playwright smoke tests.

## Task 1: Repository Scaffold

**Files:**
- Create: `backend/pyproject.toml`
- Create: `backend/app/__init__.py`
- Create: `backend/app/main.py`
- Create: `backend/tests/test_health.py`
- Create: `frontend/package.json`
- Create: `frontend/index.html`
- Create: `frontend/src/main.ts`
- Create: `frontend/src/App.vue`
- Create: `frontend/src/router/index.ts`
- Create: `frontend/src/styles/base.css`
- Create: `deploy/.env.example`

- [ ] **Step 1: Create backend package metadata**

Create `backend/pyproject.toml` with:

```toml
[project]
name = "ai-portal-backend"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
  "fastapi>=0.115.0",
  "uvicorn[standard]>=0.30.0",
  "sqlalchemy>=2.0.0",
  "alembic>=1.13.0",
  "pymysql>=1.1.0",
  "pydantic-settings>=2.4.0",
  "python-jose[cryptography]>=3.3.0",
  "passlib[bcrypt]>=1.7.4",
  "python-multipart>=0.0.9"
]

[project.optional-dependencies]
dev = [
  "pytest>=8.0.0",
  "httpx>=0.27.0",
  "ruff>=0.6.0"
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
```

- [ ] **Step 2: Write a failing backend health test**

Create `backend/tests/test_health.py`:

```python
from fastapi.testclient import TestClient

from app.main import app


def test_health_check_returns_ok():
    client = TestClient(app)
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
```

- [ ] **Step 3: Run the backend health test and verify it fails**

Run: `cd backend && pytest tests/test_health.py -q`

Expected: FAIL because `app.main` or `/api/health` is not implemented.

- [ ] **Step 4: Implement minimal FastAPI app**

Create `backend/app/__init__.py` as an empty package marker.

Create `backend/app/main.py`:

```python
from fastapi import FastAPI

app = FastAPI(title="AI Portal API")


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
```

- [ ] **Step 5: Verify backend health test passes**

Run: `cd backend && pytest tests/test_health.py -q`

Expected: PASS.

- [ ] **Step 6: Create frontend package metadata**

Create `frontend/package.json`:

```json
{
  "name": "ai-portal-frontend",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite --host 127.0.0.1",
    "build": "vue-tsc -b && vite build",
    "test:unit": "vitest run",
    "test:e2e": "playwright test",
    "lint": "eslint ."
  },
  "dependencies": {
    "@vitejs/plugin-vue": "^5.0.0",
    "axios": "^1.7.0",
    "pinia": "^2.2.0",
    "vue": "^3.5.0",
    "vue-router": "^4.4.0"
  },
  "devDependencies": {
    "@playwright/test": "^1.45.0",
    "@types/node": "^22.0.0",
    "@vue/test-utils": "^2.4.0",
    "typescript": "^5.5.0",
    "vite": "^5.4.0",
    "vitest": "^2.0.0",
    "vue-tsc": "^2.0.0"
  }
}
```

- [ ] **Step 7: Create minimal Vue app**

Create `frontend/index.html`:

```html
<div id="app"></div>
<script type="module" src="/src/main.ts"></script>
```

Create `frontend/src/main.ts`:

```ts
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'
import './styles/base.css'

createApp(App).use(createPinia()).use(router).mount('#app')
```

Create `frontend/src/App.vue`:

```vue
<template>
  <router-view />
</template>
```

Create `frontend/src/router/index.ts`:

```ts
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'portal-home',
      component: () => import('../views/portal/PortalHome.vue')
    }
  ]
})

export default router
```

Create `frontend/src/styles/base.css`:

```css
:root {
  font-family: Inter, "PingFang SC", "Microsoft YaHei", Arial, sans-serif;
  color: #1f2937;
  background: #f6f7f9;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
}

button,
input,
textarea,
select {
  font: inherit;
}
```

- [ ] **Step 8: Create deployment environment example**

Create `deploy/.env.example`:

```env
MYSQL_DATABASE=ai_portal
MYSQL_USER=ai_portal
MYSQL_PASSWORD=change-me
MYSQL_ROOT_PASSWORD=change-root
DATABASE_URL=mysql+pymysql://ai_portal:change-me@mysql:3306/ai_portal
JWT_SECRET_KEY=change-this-secret
ADMIN_INITIAL_USERNAME=admin
ADMIN_INITIAL_PASSWORD=change-admin-password
UPLOAD_DIR=uploads
```

- [ ] **Step 9: Commit scaffold**

Run:

```bash
git add backend frontend deploy
git commit -m "chore: scaffold AI portal app"
```

## Task 2: Backend Configuration, Database, and Models

**Files:**
- Create: `backend/app/core/config.py`
- Create: `backend/app/db/session.py`
- Create: `backend/app/models/admin_user.py`
- Create: `backend/app/models/application.py`
- Create: `backend/app/models/category.py`
- Create: `backend/app/models/tag.py`
- Create: `backend/app/models/portal_settings.py`
- Create: `backend/app/models/__init__.py`
- Create: `backend/tests/test_models.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: Write model tests**

Create `backend/tests/test_models.py`:

```python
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
```

- [ ] **Step 2: Run tests and verify failure**

Run: `cd backend && pytest tests/test_models.py -q`

Expected: FAIL because model modules are missing.

- [ ] **Step 3: Implement configuration**

Create `backend/app/core/config.py`:

```python
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite+pysqlite:///:memory:"
    jwt_secret_key: str = "dev-secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 120
    upload_dir: str = "uploads"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
```

- [ ] **Step 4: Implement database base and session**

Create `backend/app/db/session.py`:

```python
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings


class Base(DeclarativeBase):
    pass


engine = create_engine(get_settings().database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

- [ ] **Step 5: Implement SQLAlchemy models**

Create the model files with SQLAlchemy 2 `Mapped` columns. Required columns must match the design spec names. Use these defaults:

```python
status: Mapped[str] = mapped_column(String(20), default="draft", index=True)
sort_order: Mapped[int] = mapped_column(Integer, default=0)
is_featured: Mapped[bool] = mapped_column(Boolean, default=False)
portal_name: Mapped[str] = mapped_column(String(120), default="AI Portal")
background_type: Mapped[str] = mapped_column(String(20), default="color")
is_active: Mapped[bool] = mapped_column(Boolean, default=True)
```

Create `backend/app/models/__init__.py` exporting:

```python
from app.models.admin_user import AdminUser
from app.models.application import Application, application_tags
from app.models.category import Category
from app.models.portal_settings import PortalSettings
from app.models.tag import Tag

__all__ = [
    "AdminUser",
    "Application",
    "Category",
    "PortalSettings",
    "Tag",
    "application_tags",
]
```

- [ ] **Step 6: Verify model tests pass**

Run: `cd backend && pytest tests/test_models.py -q`

Expected: PASS.

- [ ] **Step 7: Commit models**

Run:

```bash
git add backend/app/core backend/app/db backend/app/models backend/tests/test_models.py
git commit -m "feat: add backend data models"
```

## Task 3: Backend Auth

**Files:**
- Create: `backend/app/core/security.py`
- Create: `backend/app/schemas/auth.py`
- Create: `backend/app/routers/admin_auth.py`
- Create: `backend/tests/test_admin_auth.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: Write auth API tests**

Create `backend/tests/test_admin_auth.py`:

```python
from fastapi.testclient import TestClient

from app.main import app


def test_login_rejects_invalid_credentials():
    client = TestClient(app)
    response = client.post(
        "/api/admin/auth/login",
        json={"username": "missing", "password": "wrong"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"


def test_me_requires_token():
    client = TestClient(app)
    response = client.get("/api/admin/auth/me")

    assert response.status_code == 401
```

- [ ] **Step 2: Run auth tests and verify failure**

Run: `cd backend && pytest tests/test_admin_auth.py -q`

Expected: FAIL because auth router is missing.

- [ ] **Step 3: Implement security helpers**

Create `backend/app/core/security.py`:

```python
from datetime import UTC, datetime, timedelta

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import get_settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_access_token(subject: str) -> str:
    settings = get_settings()
    expires_at = datetime.now(UTC) + timedelta(minutes=settings.jwt_expire_minutes)
    payload = {"sub": subject, "exp": expires_at}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> str | None:
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        subject = payload.get("sub")
    except JWTError:
        return None
    return subject if isinstance(subject, str) else None
```

- [ ] **Step 4: Implement auth schemas and router**

Create `backend/app/schemas/auth.py` with `LoginRequest`, `TokenResponse`, and `AdminMeResponse`.

Create `backend/app/routers/admin_auth.py` with:

- `POST /login`: verify username/password against `admin_users`.
- `GET /me`: read bearer token and return current admin.
- `POST /logout`: return `{"ok": true}`.
- `get_current_admin`: dependency used by later admin routers.

If no admin user exists, login returns 401. Seed creation is handled in a later deployment task.

- [ ] **Step 5: Register auth router**

Modify `backend/app/main.py`:

```python
from app.routers import admin_auth

app.include_router(admin_auth.router, prefix="/api/admin/auth", tags=["admin-auth"])
```

- [ ] **Step 6: Verify auth tests pass**

Run: `cd backend && pytest tests/test_admin_auth.py -q`

Expected: PASS.

- [ ] **Step 7: Commit auth**

Run:

```bash
git add backend/app/core/security.py backend/app/schemas backend/app/routers backend/app/main.py backend/tests/test_admin_auth.py
git commit -m "feat: add admin authentication"
```

## Task 4: Public Catalog and Settings APIs

**Files:**
- Create: `backend/app/schemas/catalog.py`
- Create: `backend/app/schemas/settings.py`
- Create: `backend/app/routers/public.py`
- Create: `backend/tests/test_public_api.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: Write public API tests**

Create `backend/tests/test_public_api.py`:

```python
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


def test_public_categories_only_returns_active_categories(client, db_session):
    active = Category(name="Writing", code="writing", sort_order=1, is_active=True)
    inactive = Category(name="Hidden", code="hidden", sort_order=2, is_active=False)
    db_session.add_all([active, inactive])
    db_session.commit()

    response = client.get("/api/public/categories")

    assert response.status_code == 200
    assert response.json() == [{"id": active.id, "name": "Writing", "code": "writing", "sort_order": 1}]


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
```

- [ ] **Step 2: Run tests and verify failure**

Run: `cd backend && pytest tests/test_public_api.py -q`

Expected: FAIL because public router and test fixtures are missing.

- [ ] **Step 3: Add database test fixtures**

Create `backend/tests/conftest.py` using an in-memory SQLite engine, overriding `get_db`, and creating all metadata before each test:

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.session import Base, get_db
from app.main import app
from app.models import AdminUser, Application, Category, PortalSettings, Tag


@pytest.fixture()
def db_session():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(engine)
    session = TestingSession()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()
```

- [ ] **Step 4: Implement catalog schemas and public router**

Create response schemas for category, tag, app summary, app detail, and portal settings.

Create `backend/app/routers/public.py` with:

- `GET /settings`: return first `PortalSettings` row or default schema.
- `GET /categories`: return active categories ordered by `sort_order`.
- `GET /tags`: return active tags ordered by name.
- `GET /applications`: return published applications with optional `keyword`, `category_id`, `featured`.
- `GET /applications/{id}`: return published application or 404.

- [ ] **Step 5: Register public router**

Modify `backend/app/main.py`:

```python
from app.routers import public

app.include_router(public.router, prefix="/api/public", tags=["public"])
```

- [ ] **Step 6: Verify public tests pass**

Run: `cd backend && pytest tests/test_public_api.py -q`

Expected: PASS.

- [ ] **Step 7: Commit public APIs**

Run:

```bash
git add backend/app/schemas backend/app/routers/public.py backend/app/main.py backend/tests
git commit -m "feat: add public catalog APIs"
```

## Task 5: Admin Catalog, Recommendations, Settings, and Upload APIs

**Files:**
- Create: `backend/app/routers/admin_catalog.py`
- Create: `backend/app/routers/admin_settings.py`
- Create: `backend/tests/test_admin_catalog.py`
- Create: `backend/tests/test_admin_settings.py`
- Modify: `backend/app/main.py`

- [ ] **Step 1: Write admin API tests**

Create tests that authenticate with a seeded admin and assert:

- unauthenticated admin catalog requests return 401.
- creating an application persists name, URL, category, tags, status.
- changing status to `published` makes the app visible from public API.
- setting `is_featured` and `featured_order` changes public recommendation order.
- updating portal settings changes `GET /api/public/settings`.
- uploading `.txt` to branding upload returns 400.

- [ ] **Step 2: Run tests and verify failure**

Run: `cd backend && pytest tests/test_admin_catalog.py tests/test_admin_settings.py -q`

Expected: FAIL because admin routers are missing.

- [ ] **Step 3: Implement admin catalog router**

Create `backend/app/routers/admin_catalog.py` with authenticated endpoints for:

- applications list/create/read/update/delete.
- patch status.
- patch sort.
- patch featured state/order.
- categories list/create/update/delete.
- tags list/create/update/delete.

Use `get_current_admin` as a dependency on every route.

- [ ] **Step 4: Implement admin settings and upload router**

Create `backend/app/routers/admin_settings.py` with:

- `GET /settings`
- `PUT /settings`
- `POST /uploads/branding`

Upload rules:

- accept `.png`, `.jpg`, `.jpeg`, `.webp`, `.svg`.
- reject files larger than 2 MB.
- generate server filename with `uuid4`.
- save below configured `UPLOAD_DIR/branding`.
- return `{"url": "/uploads/branding/<filename>"}`.

- [ ] **Step 5: Register routers and upload static mount**

Modify `backend/app/main.py`:

```python
from fastapi.staticfiles import StaticFiles

from app.core.config import get_settings
from app.routers import admin_catalog, admin_settings

settings = get_settings()
app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")
app.include_router(admin_catalog.router, prefix="/api/admin", tags=["admin-catalog"])
app.include_router(admin_settings.router, prefix="/api/admin", tags=["admin-settings"])
```

- [ ] **Step 6: Verify admin tests pass**

Run: `cd backend && pytest tests/test_admin_catalog.py tests/test_admin_settings.py -q`

Expected: PASS.

- [ ] **Step 7: Commit admin APIs**

Run:

```bash
git add backend/app/routers backend/app/main.py backend/tests
git commit -m "feat: add admin catalog management APIs"
```

## Task 6: Frontend API Layer and Stores

**Files:**
- Create: `frontend/src/api/http.ts`
- Create: `frontend/src/api/public.ts`
- Create: `frontend/src/api/admin.ts`
- Create: `frontend/src/stores/auth.ts`
- Create: `frontend/src/stores/favorites.ts`
- Create: `frontend/src/stores/portalSettings.ts`
- Create: `frontend/tests/favorites.test.ts`

- [ ] **Step 1: Write favorites store test**

Create `frontend/tests/favorites.test.ts`:

```ts
import { setActivePinia, createPinia } from 'pinia'
import { beforeEach, describe, expect, it } from 'vitest'
import { useFavoritesStore } from '../src/stores/favorites'

describe('favorites store', () => {
  beforeEach(() => {
    localStorage.clear()
    setActivePinia(createPinia())
  })

  it('toggles and persists favorite app ids', () => {
    const store = useFavoritesStore()

    store.toggle('app-1')

    expect(store.isFavorite('app-1')).toBe(true)
    expect(JSON.parse(localStorage.getItem('ai-portal:favorites') || '[]')).toEqual(['app-1'])

    store.toggle('app-1')

    expect(store.isFavorite('app-1')).toBe(false)
  })
})
```

- [ ] **Step 2: Run test and verify failure**

Run: `cd frontend && npm run test:unit -- favorites.test.ts`

Expected: FAIL because the store does not exist.

- [ ] **Step 3: Implement HTTP client and typed API wrappers**

Implement:

- `http.ts`: Axios instance with `baseURL: '/api'`, JSON headers, and bearer token injection from auth store.
- `public.ts`: `getPortalSettings`, `getCategories`, `getTags`, `getApplications`, `getApplication`.
- `admin.ts`: login/me/logout, CRUD wrappers, upload branding.

- [ ] **Step 4: Implement stores**

Implement:

- `auth.ts`: token persistence in `localStorage`, `login`, `logout`, `isAuthenticated`.
- `favorites.ts`: local app ID set persisted under `ai-portal:favorites`.
- `portalSettings.ts`: public settings load state with fallback portal name `AI Portal`.

- [ ] **Step 5: Verify frontend store test passes**

Run: `cd frontend && npm run test:unit -- favorites.test.ts`

Expected: PASS.

- [ ] **Step 6: Commit frontend API foundation**

Run:

```bash
git add frontend/src/api frontend/src/stores frontend/tests
git commit -m "feat: add frontend API clients and stores"
```

## Task 7: Public Portal UI

**Files:**
- Create: `frontend/src/views/portal/PortalHome.vue`
- Create: `frontend/src/components/portal/CategoryRail.vue`
- Create: `frontend/src/components/portal/PortalSearch.vue`
- Create: `frontend/src/components/portal/ApplicationCard.vue`
- Create: `frontend/src/components/portal/ApplicationDrawer.vue`
- Create: `frontend/src/components/portal/PortalEmptyState.vue`
- Create: `frontend/tests/portal-home.test.ts`

- [ ] **Step 1: Write portal component tests**

Create `frontend/tests/portal-home.test.ts` asserting:

- the search input emits keyword updates.
- clicking a card opens the detail drawer.
- clicking the favorite button updates the favorites store.
- when no apps are returned, empty state text is visible.

- [ ] **Step 2: Run tests and verify failure**

Run: `cd frontend && npm run test:unit -- portal-home.test.ts`

Expected: FAIL because portal components are missing.

- [ ] **Step 3: Implement desktop portal layout**

Implement `PortalHome.vue` with:

- top branding header using portal settings.
- left category rail with All, Featured, Favorites, and API categories.
- top search input.
- card grid.
- right-side application drawer.
- loading, error, and empty states.

Use CSS grid with a fixed left rail and desktop minimum width. Do not implement mobile-specific layout.

- [ ] **Step 4: Implement portal components**

Implement focused components:

- `CategoryRail.vue`: category selection and counts.
- `PortalSearch.vue`: debounced or immediate keyword input.
- `ApplicationCard.vue`: summary card and favorite button.
- `ApplicationDrawer.vue`: detail panel with open app action.
- `PortalEmptyState.vue`: empty search/filter result.

- [ ] **Step 5: Verify portal tests pass and build succeeds**

Run:

```bash
cd frontend && npm run test:unit -- portal-home.test.ts
cd frontend && npm run build
```

Expected: PASS and successful production build.

- [ ] **Step 6: Commit portal UI**

Run:

```bash
git add frontend/src/views/portal frontend/src/components/portal frontend/tests/portal-home.test.ts
git commit -m "feat: add public portal workspace"
```

## Task 8: Admin Login and Shell

**Files:**
- Create: `frontend/src/views/admin/AdminLogin.vue`
- Create: `frontend/src/views/admin/AdminLayout.vue`
- Modify: `frontend/src/router/index.ts`
- Create: `frontend/tests/admin-auth.test.ts`

- [ ] **Step 1: Write admin auth tests**

Create `frontend/tests/admin-auth.test.ts` asserting:

- unauthenticated navigation to `/admin/applications` redirects to `/admin/login`.
- login form calls auth store and routes to `/admin/applications`.
- logout clears token and routes back to login.

- [ ] **Step 2: Run tests and verify failure**

Run: `cd frontend && npm run test:unit -- admin-auth.test.ts`

Expected: FAIL because admin routes and views are missing.

- [ ] **Step 3: Add admin routes with guard**

Modify `frontend/src/router/index.ts` to include:

- `/admin/login`
- `/admin` shell route requiring auth.
- child routes for applications, categories, tags, recommendations, settings.

Guard checks `useAuthStore().isAuthenticated`.

- [ ] **Step 4: Implement login and admin shell**

Implement:

- `AdminLogin.vue`: username/password form, generic login error, submit disabled while loading.
- `AdminLayout.vue`: desktop sidebar menu, top bar, logout button, `<router-view />`.

- [ ] **Step 5: Verify tests pass**

Run: `cd frontend && npm run test:unit -- admin-auth.test.ts`

Expected: PASS.

- [ ] **Step 6: Commit admin shell**

Run:

```bash
git add frontend/src/views/admin frontend/src/router/index.ts frontend/tests/admin-auth.test.ts
git commit -m "feat: add admin login and shell"
```

## Task 9: Admin Catalog Screens

**Files:**
- Create: `frontend/src/views/admin/AdminApplications.vue`
- Create: `frontend/src/views/admin/AdminCategories.vue`
- Create: `frontend/src/views/admin/AdminTags.vue`
- Create: `frontend/src/components/admin/ApplicationForm.vue`
- Create: `frontend/src/components/admin/CategoryForm.vue`
- Create: `frontend/src/components/admin/TagForm.vue`
- Create: `frontend/tests/admin-catalog.test.ts`

- [ ] **Step 1: Write admin catalog tests**

Create `frontend/tests/admin-catalog.test.ts` asserting:

- application form requires name and valid URL.
- category form requires name and code.
- tag form requires name and code.
- application list shows published/offline/draft status.
- save buttons call the matching API wrapper.

- [ ] **Step 2: Run tests and verify failure**

Run: `cd frontend && npm run test:unit -- admin-catalog.test.ts`

Expected: FAIL because admin catalog views are missing.

- [ ] **Step 3: Implement application management**

Implement:

- table with filters for keyword, status, category.
- create/edit form for name, description, URL, icon URL, category, tags, scenario, usage guide, status, featured, sort fields.
- status patch controls.

- [ ] **Step 4: Implement category and tag management**

Implement:

- category table and form with name, code, sort order, active flag.
- tag table and form with name, code, color, active flag.

- [ ] **Step 5: Verify tests pass**

Run: `cd frontend && npm run test:unit -- admin-catalog.test.ts`

Expected: PASS.

- [ ] **Step 6: Commit admin catalog screens**

Run:

```bash
git add frontend/src/views/admin frontend/src/components/admin frontend/tests/admin-catalog.test.ts
git commit -m "feat: add admin catalog screens"
```

## Task 10: Admin Recommendations and Portal Settings

**Files:**
- Create: `frontend/src/views/admin/AdminRecommendations.vue`
- Create: `frontend/src/views/admin/AdminSettings.vue`
- Create: `frontend/src/components/admin/BrandingUpload.vue`
- Create: `frontend/tests/admin-settings.test.ts`

- [ ] **Step 1: Write settings tests**

Create `frontend/tests/admin-settings.test.ts` asserting:

- portal name is required.
- selecting background type image shows upload control.
- successful branding upload writes returned URL into settings form.
- recommendation order changes call the featured update API.

- [ ] **Step 2: Run tests and verify failure**

Run: `cd frontend && npm run test:unit -- admin-settings.test.ts`

Expected: FAIL because recommendations and settings views are missing.

- [ ] **Step 3: Implement recommendations**

Implement:

- list of featured applications ordered by `featured_order`.
- selector for adding published applications to featured list.
- numeric or drag-free up/down controls for order changes.
- save action that patches featured state/order.

- [ ] **Step 4: Implement portal settings**

Implement:

- form for portal name, logo upload, background type, background color, background image upload.
- desktop preview area using current settings values.
- save action that calls `PUT /api/admin/settings`.

- [ ] **Step 5: Verify tests pass and build succeeds**

Run:

```bash
cd frontend && npm run test:unit -- admin-settings.test.ts
cd frontend && npm run build
```

Expected: PASS and successful production build.

- [ ] **Step 6: Commit admin operations**

Run:

```bash
git add frontend/src/views/admin frontend/src/components/admin frontend/tests/admin-settings.test.ts
git commit -m "feat: add admin recommendations and branding settings"
```

## Task 11: Migrations, Seed, Deployment, and Docs

**Files:**
- Create: `backend/alembic.ini`
- Create: `backend/alembic/env.py`
- Create: `backend/alembic/versions/0001_initial.py`
- Create: `backend/app/scripts/create_admin.py`
- Create: `deploy/docker-compose.yml`
- Create: `deploy/nginx.conf`
- Create: `docs/deployment.md`

- [ ] **Step 1: Create Alembic initial migration**

Add migration creating tables:

- `admin_users`
- `categories`
- `tags`
- `applications`
- `application_tags`
- `portal_settings`

Indexes:

- `applications.status`
- `applications.is_featured`
- `categories.code` unique.
- `tags.code` unique.
- `admin_users.username` unique.

- [ ] **Step 2: Create admin seed script**

Create `backend/app/scripts/create_admin.py` that reads `ADMIN_INITIAL_USERNAME` and `ADMIN_INITIAL_PASSWORD`, hashes the password, and inserts the admin user if it does not exist.

- [ ] **Step 3: Create Docker Compose**

Create `deploy/docker-compose.yml` with services:

- `mysql`: MySQL 8 with env file.
- `backend`: FastAPI service exposing 8000, depending on MySQL.
- `frontend`: Nginx serving built frontend and reverse proxying `/api`.

- [ ] **Step 4: Create Nginx config**

Create `deploy/nginx.conf`:

```nginx
server {
  listen 80;
  server_name _;

  root /usr/share/nginx/html;
  index index.html;

  location /api/ {
    proxy_pass http://backend:8000/api/;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
  }

  location /uploads/ {
    proxy_pass http://backend:8000/uploads/;
  }

  location / {
    try_files $uri $uri/ /index.html;
  }
}
```

- [ ] **Step 5: Write deployment docs**

Create `docs/deployment.md` covering:

- required environment variables.
- migration command.
- initial admin creation command.
- frontend build command.
- Docker Compose startup command.
- Nginx routing behavior.

- [ ] **Step 6: Run backend test suite**

Run: `cd backend && pytest -q`

Expected: PASS.

- [ ] **Step 7: Run frontend test suite and build**

Run:

```bash
cd frontend && npm run test:unit
cd frontend && npm run build
```

Expected: PASS and successful build.

- [ ] **Step 8: Commit deployment assets**

Run:

```bash
git add backend/alembic.ini backend/alembic backend/app/scripts deploy docs/deployment.md
git commit -m "chore: add migrations and deployment docs"
```

## Task 12: End-to-End Desktop Acceptance

**Files:**
- Create: `frontend/e2e/portal-admin.spec.ts`
- Create: `frontend/playwright.config.ts`
- Modify: `docs/deployment.md`

- [ ] **Step 1: Write Playwright smoke test**

Create `frontend/e2e/portal-admin.spec.ts` covering:

- admin login.
- update portal name.
- create category.
- create tag.
- create published app.
- mark app featured.
- visit `/`.
- verify portal name, app card, search result, favorite toggle, detail drawer, and open-app link.

- [ ] **Step 2: Run e2e test and verify failure if server is not running**

Run: `cd frontend && npm run test:e2e`

Expected without dev servers: FAIL with connection error. This confirms Playwright is wired.

- [ ] **Step 3: Start local services**

Run backend: `cd backend && uvicorn app.main:app --reload --port 8000`

Run frontend: `cd frontend && npm run dev`

Use a local MySQL database with migrated schema and seeded admin.

- [ ] **Step 4: Run Playwright smoke test**

Run: `cd frontend && npm run test:e2e`

Expected: PASS.

- [ ] **Step 5: Update deployment docs with acceptance checklist**

Add a checklist to `docs/deployment.md`:

- admin can log in.
- branding appears on portal.
- created published app appears on portal.
- draft app is hidden from portal.
- search finds app by name, description, tag, or scenario.
- favorite persists after reload.
- detail drawer opens and contains application URL.

- [ ] **Step 6: Commit acceptance tests**

Run:

```bash
git add frontend/e2e frontend/playwright.config.ts docs/deployment.md
git commit -m "test: add desktop acceptance smoke test"
```

## Final Verification

- [ ] Run backend tests: `cd backend && pytest -q`
- [ ] Run frontend unit tests: `cd frontend && npm run test:unit`
- [ ] Run frontend build: `cd frontend && npm run build`
- [ ] Run Playwright smoke test against local services: `cd frontend && npm run test:e2e`
- [ ] Check Git status: `git status --short`
- [ ] Confirm no `.superpowers/` files are tracked.

## Implementation Notes

- Keep frontend desktop-first. Do not spend MVP effort on mobile-specific navigation or layouts.
- Keep first search implementation as keyword search. Do not add vector search, embeddings, or LLM ranking.
- Keep frontend favorites local only. Do not add user accounts for portal visitors.
- Keep admin auth as built-in username/password. Do not add SSO until a later spec.
- Keep uploads local behind `/uploads`. Preserve API shape so object storage can replace the implementation later.
