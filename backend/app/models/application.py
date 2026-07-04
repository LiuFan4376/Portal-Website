from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Table, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.db.session import Base

application_tags = Table(
    "application_tags",
    Base.metadata,
    Column("application_id", String(36), ForeignKey("applications.id"), primary_key=True),
    Column("tag_id", String(36), ForeignKey("tags.id"), primary_key=True),
)


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(String(500))
    entry_url: Mapped[str] = mapped_column(String(1000), nullable=False)
    icon_url: Mapped[str | None] = mapped_column(String(1000))
    category_id: Mapped[str | None] = mapped_column(String(36), ForeignKey("categories.id"))
    scenario: Mapped[str | None] = mapped_column(String(500))
    usage_guide: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="draft", index=True, nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    is_featured: Mapped[bool] = mapped_column(Boolean, default=False, index=True, nullable=False)
    featured_order: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    category: Mapped["Category | None"] = relationship(back_populates="applications")
    tags: Mapped[list["Tag"]] = relationship(secondary=application_tags, back_populates="applications")

    def __init__(self, **kwargs):
        kwargs.setdefault("status", "draft")
        kwargs.setdefault("sort_order", 0)
        kwargs.setdefault("is_featured", False)
        kwargs.setdefault("featured_order", 0)
        super().__init__(**kwargs)
