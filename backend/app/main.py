from fastapi import FastAPI

from app.routers import admin_auth, public

app = FastAPI(title="AI Portal API")

app.include_router(admin_auth.router, prefix="/api/admin/auth", tags=["admin-auth"])
app.include_router(public.router, prefix="/api/public", tags=["public"])


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
