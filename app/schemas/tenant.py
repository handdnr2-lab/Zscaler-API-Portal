from pydantic import BaseModel


class TenantCreate(BaseModel):
    customer_name: str
    main_domain: str
    sub_domain: str | None = None

    admin_id: str
    admin_password: str

    zia_cloud: str
    zia_api_key: str

    zpa_cloud: str | None = None
    zpa_api_key: str | None = None


class TenantResponse(BaseModel):
    id: int
    customer_name: str
    main_domain: str
    sub_domain: str | None = None

    admin_id: str  # password는 제외

    zia_cloud: str
    zia_api_key: str

    zpa_cloud: str | None = None
    zpa_api_key: str | None = None

    class Config:
        from_attributes = True
