from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.tenant import Tenant
from app.schemas.tenant import TenantCreate, TenantResponse

router = APIRouter(prefix="/api", tags=["tenants"])


@router.post("/tenants", response_model=TenantResponse)
def create_tenant(payload: TenantCreate, db: Session = Depends(get_db)):
    tenant = Tenant(
        customer_name=payload.customer_name,
        main_domain=payload.main_domain,
        sub_domain=payload.sub_domain,
        admin_id=payload.admin_id,
        admin_password=payload.admin_password,
        zia_cloud=payload.zia_cloud,
        zia_api_key=payload.zia_api_key,
        zpa_cloud=payload.zpa_cloud,
        zpa_api_key=payload.zpa_api_key,
    )
    db.add(tenant)
    db.commit()
    db.refresh(tenant)
    return tenant


@router.get("/tenants", response_model=list[TenantResponse])
def list_tenants(db: Session = Depends(get_db)):
    return db.query(Tenant).order_by(Tenant.id.asc()).all()


@router.put("/tenants/{tenant_id}", response_model=TenantResponse)
def update_tenant(tenant_id: int, payload: TenantCreate, db: Session = Depends(get_db)):
    tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")

    tenant.customer_name = payload.customer_name
    tenant.main_domain = payload.main_domain
    tenant.sub_domain = payload.sub_domain
    tenant.admin_id = payload.admin_id
    tenant.admin_password = payload.admin_password
    tenant.zia_cloud = payload.zia_cloud
    tenant.zia_api_key = payload.zia_api_key
    tenant.zpa_cloud = payload.zpa_cloud
    tenant.zpa_api_key = payload.zpa_api_key

    db.commit()
    db.refresh(tenant)
    return tenant


@router.delete("/tenants/{tenant_id}")
def delete_tenant(tenant_id: int, db: Session = Depends(get_db)):
    tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")

    db.delete(tenant)
    db.commit()
    return {"message": "Tenant deleted"}
