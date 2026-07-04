from pydantic import BaseModel, ConfigDict


class PortalSettingsResponse(BaseModel):
    portal_name: str = "AI Portal"
    logo_url: str | None = None
    background_type: str = "color"
    background_image_url: str | None = None
    background_color: str | None = None

    model_config = ConfigDict(from_attributes=True)


class PortalSettingsUpdateRequest(BaseModel):
    portal_name: str
    logo_url: str | None = None
    background_type: str = "color"
    background_image_url: str | None = None
    background_color: str | None = None


class UploadResponse(BaseModel):
    url: str
