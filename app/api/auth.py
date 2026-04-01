from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.config import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(payload: LoginRequest):
    if (
        payload.username != settings.portal_admin_username
        or payload.password != settings.portal_admin_password
    ):
        raise HTTPException(status_code=401, detail="아이디 또는 비밀번호가 올바르지 않습니다.")

    return {
        "access_token": "demo-token",
        "token_type": "bearer",
        "user": {
            "username": payload.username
        }
    }
