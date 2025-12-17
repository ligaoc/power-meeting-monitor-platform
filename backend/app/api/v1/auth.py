"""
认证API
"""
from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, EmailStr

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response
from app.services.auth_service import AuthService

router = APIRouter()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post("/login")
async def login(
    data: LoginRequest,
    request_id: str = Depends(get_request_id),
    db = Depends(get_db)
):
    """用户登录"""
    auth_service = AuthService(db)
    result = await auth_service.login(data.email, data.password)
    return success_response(data=result, request_id=request_id)


@router.post("/logout")
async def logout(
    current_user: dict = Depends(get_current_user),
    request_id: str = Depends(get_request_id),
    db = Depends(get_db)
):
    """用户登出"""
    auth_service = AuthService(db)
    await auth_service.logout(current_user["id"])
    return success_response(message="Logged out successfully", request_id=request_id)


@router.post("/refresh")
async def refresh_token(
    data: RefreshRequest,
    request_id: str = Depends(get_request_id),
    db = Depends(get_db)
):
    """刷新Token"""
    auth_service = AuthService(db)
    result = await auth_service.refresh_token(data.refresh_token)
    return success_response(data=result, request_id=request_id)


@router.get("/me")
async def get_current_user_info(
    current_user: dict = Depends(get_current_user),
    request_id: str = Depends(get_request_id)
):
    """获取当前用户信息"""
    return success_response(data=current_user, request_id=request_id)
