from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.db.session import Base


class PortalSettings(Base):
    __tablename__ = "portal_settings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    portal_name: Mapped[str] = mapped_column(String(120), default="AI Portal", nullable=False)
    logo_url: Mapped[str | None] = mapped_column(String(1000))
    background_type: Mapped[str] = mapped_column(String(20), default="color", nullable=False)
    background_image_url: Mapped[str | None] = mapped_column(String(1000))
    background_color: Mapped[str | None] = mapped_column(String(120))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    def __init__(self, **kwargs):
        kwargs.setdefault("portal_name", "AI Portal")
        kwargs.setdefault("background_type", "color")
        super().__init__(**kwargs)
