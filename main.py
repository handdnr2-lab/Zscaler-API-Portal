from fastapi import FastAPI
from sqlalchemy import text
from app.core.config import settings
from app.core.database import Base, engine
from app.models.tenant import Tenant
from app.api.auth import router as auth_router
from app.api.tenant import router as tenant_router

app = FastAPI(title=settings.app_name)

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(tenant_router)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/db-check")
def db_check():
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.scalar()
        return {"db": "connected", "version": version}
    except Exception as e:
        return {"db": "failed", "error": str(e)}
