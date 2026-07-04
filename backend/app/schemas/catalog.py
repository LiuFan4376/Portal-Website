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


class CategoryCreateRequest(BaseModel):
    name: str
    code: str
    sort_order: int = 0
    is_active: bool = True


class CategoryUpdateRequest(CategoryCreateRequest):
    pass


class TagCreateRequest(BaseModel):
    name: str
    code: str
    color: str | None = None
    is_active: bool = True


class TagUpdateRequest(TagCreateRequest):
    pass


class ApplicationCreateRequest(BaseModel):
    name: str
    entry_url: str
    description: str | None = None
    icon_url: str | None = None
    category_id: str | None = None
    tag_ids: list[str] = Field(default_factory=list)
    scenario: str | None = None
    usage_guide: str | None = None
    status: str = "draft"
    sort_order: int = 0
    is_featured: bool = False
    featured_order: int = 0


class ApplicationUpdateRequest(ApplicationCreateRequest):
    pass


class ApplicationStatusRequest(BaseModel):
    status: str


class ApplicationSortRequest(BaseModel):
    sort_order: int


class ApplicationFeaturedRequest(BaseModel):
    is_featured: bool
    featured_order: int = 0
