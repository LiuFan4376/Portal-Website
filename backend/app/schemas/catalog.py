from pydantic import BaseModel, ConfigDict, Field


class CategoryResponse(BaseModel):
    id: str
    name: str
    code: str
    sort_order: int

    model_config = ConfigDict(from_attributes=True)


class TagResponse(BaseModel):
    id: str
    name: str
    code: str
    color: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ApplicationSummaryResponse(BaseModel):
    id: str
    name: str
    description: str | None = None
    entry_url: str
    icon_url: str | None = None
    category: CategoryResponse | None = None
    tags: list[TagResponse] = Field(default_factory=list)
    scenario: str | None = None
    status: str
    sort_order: int
    is_featured: bool
    featured_order: int

    model_config = ConfigDict(from_attributes=True)


class ApplicationDetailResponse(ApplicationSummaryResponse):
    usage_guide: str | None = None


class ApplicationListResponse(BaseModel):
    items: list[ApplicationSummaryResponse]
