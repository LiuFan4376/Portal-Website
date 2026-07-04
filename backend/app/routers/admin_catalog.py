from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.session import get_db
from app.models import Application, Category, Tag
from app.routers.admin_auth import get_current_admin
from app.schemas.catalog import (
    ApplicationCreateRequest,
    ApplicationDetailResponse,
    ApplicationFeaturedRequest,
    ApplicationListResponse,
    ApplicationSortRequest,
    ApplicationStatusRequest,
    ApplicationSummaryResponse,
    ApplicationUpdateRequest,
    CategoryCreateRequest,
    CategoryResponse,
    CategoryUpdateRequest,
    TagCreateRequest,
    TagResponse,
    TagUpdateRequest,
)

router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.get("/applications", response_model=ApplicationListResponse)
def list_applications(db: Session = Depends(get_db)) -> ApplicationListResponse:
    applications = db.scalars(
        select(Application)
        .options(selectinload(Application.category), selectinload(Application.tags))
        .order_by(Application.sort_order, Application.name)
    ).all()
    return ApplicationListResponse(
        items=[ApplicationSummaryResponse.model_validate(application) for application in applications]
    )


@router.post("/applications", response_model=ApplicationDetailResponse, status_code=status.HTTP_201_CREATED)
def create_application(payload: ApplicationCreateRequest, db: Session = Depends(get_db)) -> ApplicationDetailResponse:
    application = Application()
    _apply_application_payload(application, payload, db)
    db.add(application)
    db.commit()
    db.refresh(application)
    return _load_application_response(application.id, db)


@router.get("/applications/{application_id}", response_model=ApplicationDetailResponse)
def get_application(application_id: str, db: Session = Depends(get_db)) -> ApplicationDetailResponse:
    return _load_application_response(application_id, db)


@router.put("/applications/{application_id}", response_model=ApplicationDetailResponse)
def update_application(
    application_id: str,
    payload: ApplicationUpdateRequest,
    db: Session = Depends(get_db),
) -> ApplicationDetailResponse:
    application = _get_application(application_id, db)
    _apply_application_payload(application, payload, db)
    db.add(application)
    db.commit()
    return _load_application_response(application_id, db)


@router.delete("/applications/{application_id}")
def delete_application(application_id: str, db: Session = Depends(get_db)) -> dict[str, bool]:
    application = _get_application(application_id, db)
    db.delete(application)
    db.commit()
    return {"ok": True}


@router.patch("/applications/{application_id}/status", response_model=ApplicationDetailResponse)
def update_application_status(
    application_id: str,
    payload: ApplicationStatusRequest,
    db: Session = Depends(get_db),
) -> ApplicationDetailResponse:
    application = _get_application(application_id, db)
    application.status = payload.status
    db.add(application)
    db.commit()
    return _load_application_response(application_id, db)


@router.patch("/applications/{application_id}/sort", response_model=ApplicationDetailResponse)
def update_application_sort(
    application_id: str,
    payload: ApplicationSortRequest,
    db: Session = Depends(get_db),
) -> ApplicationDetailResponse:
    application = _get_application(application_id, db)
    application.sort_order = payload.sort_order
    db.add(application)
    db.commit()
    return _load_application_response(application_id, db)


@router.patch("/applications/{application_id}/featured", response_model=ApplicationDetailResponse)
def update_application_featured(
    application_id: str,
    payload: ApplicationFeaturedRequest,
    db: Session = Depends(get_db),
) -> ApplicationDetailResponse:
    application = _get_application(application_id, db)
    application.is_featured = payload.is_featured
    application.featured_order = payload.featured_order
    db.add(application)
    db.commit()
    return _load_application_response(application_id, db)


@router.get("/categories", response_model=list[CategoryResponse])
def list_categories(db: Session = Depends(get_db)) -> list[CategoryResponse]:
    categories = db.scalars(select(Category).order_by(Category.sort_order, Category.name)).all()
    return [CategoryResponse.model_validate(category) for category in categories]


@router.post("/categories", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreateRequest, db: Session = Depends(get_db)) -> CategoryResponse:
    category = Category(**payload.model_dump())
    db.add(category)
    db.commit()
    db.refresh(category)
    return CategoryResponse.model_validate(category)


@router.put("/categories/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: str,
    payload: CategoryUpdateRequest,
    db: Session = Depends(get_db),
) -> CategoryResponse:
    category = _get_category(category_id, db)
    for field, value in payload.model_dump().items():
        setattr(category, field, value)
    db.add(category)
    db.commit()
    db.refresh(category)
    return CategoryResponse.model_validate(category)


@router.delete("/categories/{category_id}")
def delete_category(category_id: str, db: Session = Depends(get_db)) -> dict[str, bool]:
    category = _get_category(category_id, db)
    db.delete(category)
    db.commit()
    return {"ok": True}


@router.get("/tags", response_model=list[TagResponse])
def list_tags(db: Session = Depends(get_db)) -> list[TagResponse]:
    tags = db.scalars(select(Tag).order_by(Tag.name)).all()
    return [TagResponse.model_validate(tag) for tag in tags]


@router.post("/tags", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
def create_tag(payload: TagCreateRequest, db: Session = Depends(get_db)) -> TagResponse:
    tag = Tag(**payload.model_dump())
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return TagResponse.model_validate(tag)


@router.put("/tags/{tag_id}", response_model=TagResponse)
def update_tag(tag_id: str, payload: TagUpdateRequest, db: Session = Depends(get_db)) -> TagResponse:
    tag = _get_tag(tag_id, db)
    for field, value in payload.model_dump().items():
        setattr(tag, field, value)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return TagResponse.model_validate(tag)


@router.delete("/tags/{tag_id}")
def delete_tag(tag_id: str, db: Session = Depends(get_db)) -> dict[str, bool]:
    tag = _get_tag(tag_id, db)
    db.delete(tag)
    db.commit()
    return {"ok": True}


def _apply_application_payload(
    application: Application,
    payload: ApplicationCreateRequest | ApplicationUpdateRequest,
    db: Session,
) -> None:
    data = payload.model_dump(exclude={"tag_ids"})
    for field, value in data.items():
        setattr(application, field, value)

    if payload.category_id is not None:
        _get_category(payload.category_id, db)

    tags = []
    for tag_id in payload.tag_ids:
        tags.append(_get_tag(tag_id, db))
    application.tags = tags


def _load_application_response(application_id: str, db: Session) -> ApplicationDetailResponse:
    application = db.scalar(
        select(Application)
        .options(selectinload(Application.category), selectinload(Application.tags))
        .where(Application.id == application_id)
    )
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return ApplicationDetailResponse.model_validate(application)


def _get_application(application_id: str, db: Session) -> Application:
    application = db.get(Application, application_id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return application


def _get_category(category_id: str, db: Session) -> Category:
    category = db.get(Category, category_id)
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category


def _get_tag(tag_id: str, db: Session) -> Tag:
    tag = db.get(Tag, tag_id)
    if tag is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tag not found")
    return tag
