from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models import PortalSettings
from app.routers.admin_auth import get_current_admin
from app.schemas.settings import PortalSettingsResponse, PortalSettingsUpdateRequest, UploadResponse

router = APIRouter(dependencies=[Depends(get_current_admin)])

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
MAX_UPLOAD_BYTES = 2 * 1024 * 1024


@router.get("/settings", response_model=PortalSettingsResponse)
def get_admin_settings(db: Session = Depends(get_db)) -> PortalSettingsResponse:
    settings = _get_or_create_settings(db)
    return PortalSettingsResponse.model_validate(settings)


@router.put("/settings", response_model=PortalSettingsResponse)
def update_admin_settings(
    payload: PortalSettingsUpdateRequest,
    db: Session = Depends(get_db),
) -> PortalSettingsResponse:
    settings = _get_or_create_settings(db)
    for field, value in payload.model_dump().items():
        setattr(settings, field, value)
    db.add(settings)
    db.commit()
    db.refresh(settings)
    return PortalSettingsResponse.model_validate(settings)


@router.post("/uploads/branding", response_model=UploadResponse)
async def upload_branding(file: UploadFile) -> UploadResponse:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unsupported file type")

    content = await file.read()
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="File too large")

    upload_dir = Path(get_settings().upload_dir) / "branding"
    upload_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{uuid4()}{suffix}"
    target = upload_dir / filename
    target.write_bytes(content)

    return UploadResponse(url=f"/uploads/branding/{filename}")


def _get_or_create_settings(db: Session) -> PortalSettings:
    settings = db.scalar(select(PortalSettings).order_by(PortalSettings.updated_at.desc()))
    if settings is not None:
        return settings

    settings = PortalSettings()
    db.add(settings)
    db.commit()
    db.refresh(settings)
    return settings
