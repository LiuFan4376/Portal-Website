from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import Select, or_, select
from sqlalchemy.orm import Session, selectinload

from app.db.session import get_db
from app.models import Application, Category, PortalSettings, Tag
from app.schemas.catalog import (
    ApplicationDetailResponse,
    ApplicationListResponse,
    ApplicationSummaryResponse,
    CategoryResponse,
    TagResponse,
)
from app.schemas.settings import PortalSettingsResponse

router = APIRouter()


@router.get("/settings", response_model=PortalSettingsResponse)
def get_public_settings(db: Session = Depends(get_db)) -> PortalSettingsResponse:
    settings = db.scalar(select(PortalSettings).order_by(PortalSettings.updated_at.desc()))
    if settings is None:
        return PortalSettingsResponse()
    return PortalSettingsResponse.model_validate(settings)


@router.get("/categories", response_model=list[CategoryResponse])
def get_public_categories(db: Session = Depends(get_db)) -> list[CategoryResponse]:
    categories = db.scalars(
        select(Category).where(Category.is_active.is_(True)).order_by(Category.sort_order, Category.name)
    ).all()
    return [CategoryResponse.model_validate(category) for category in categories]


@router.get("/tags", response_model=list[TagResponse])
def get_public_tags(db: Session = Depends(get_db)) -> list[TagResponse]:
    tags = db.scalars(select(Tag).where(Tag.is_active.is_(True)).order_by(Tag.name)).all()
    return [TagResponse.model_validate(tag) for tag in tags]


@router.get("/applications", response_model=ApplicationListResponse)
def get_public_applications(
    keyword: str | None = Query(default=None),
    category_id: str | None = Query(default=None),
    featured: bool | None = Query(default=None),
    db: Session = Depends(get_db),
) -> ApplicationListResponse:
    query = _published_applications_query()

    if category_id:
        query = query.where(Application.category_id == category_id)

    if featured is not None:
        query = query.where(Application.is_featured.is_(featured))

    if keyword:
        query = _apply_keyword_filter(query, keyword)

    applications = db.scalars(
        query.order_by(Application.featured_order, Application.sort_order, Application.name)
    ).all()
    return ApplicationListResponse(
        items=[ApplicationSummaryResponse.model_validate(application) for application in applications]
    )

@router.get("/applications/{application_id}", response_model=ApplicationDetailResponse)
def get_public_application(application_id: str, db: Session = Depends(get_db)) -> ApplicationDetailResponse:
    application = db.scalar(
        _published_applications_query().where(Application.id == application_id)
    )
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return ApplicationDetailResponse.model_validate(application)


def _published_applications_query() -> Select[tuple[Application]]:
    return (
        select(Application)
        .options(
            selectinload(Application.category),
            selectinload(Application.tags),
        )
        .where(Application.status == "published")
    )


def _apply_keyword_filter(query: Select[tuple[Application]], keyword: str) -> Select[tuple[Application]]:
    pattern = f"%{keyword.strip()}%"
    return query.outerjoin(Application.category).outerjoin(Application.tags).where(
        or_(
            Application.name.ilike(pattern),
            Application.description.ilike(pattern),
            Application.scenario.ilike(pattern),
            Category.name.ilike(pattern),
            Tag.name.ilike(pattern),
        )
    )
