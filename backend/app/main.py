from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import get_settings
from app.routers import admin_auth, admin_catalog, admin_settings, public

app = FastAPI(title="AI Portal API")

settings = get_settings()
Path(settings.upload_dir).mkdir(parents=True, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")
app.include_router(admin_auth.router, prefix="/api/admin/auth", tags=["admin-auth"])
app.include_router(admin_catalog.router, prefix="/api/admin", tags=["admin-catalog"])
app.include_router(admin_settings.router, prefix="/api/admin", tags=["admin-settings"])
app.include_router(public.router, prefix="/api/public", tags=["public"])


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
