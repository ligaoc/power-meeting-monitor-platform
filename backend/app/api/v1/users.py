"""
用户管理API
"""
from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user, require_roles
from app.schemas.response import success_response, paginated_response
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService

router = APIRouter()


@router.get("")
async def list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    is_active: Optional[bool] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """获取用户列表"""
    user_service = UserService(db)
    items, total = await user_service.list_users(
        page=page, page_size=page_size, keyword=keyword, is_active=is_active
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_user(
    data: UserCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """创建用户"""
    user_service = UserService(db)
    result = await user_service.create_user(data)
    return success_response(data=result, message="User created", request_id=request_id)


@router.get("/{user_id}")
async def get_user(
    user_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取用户详情"""
    user_service = UserService(db)
    result = await user_service.get_user(str(user_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{user_id}")
async def update_user(
    user_id: UUID,
    data: UserUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """更新用户"""
    user_service = UserService(db)
    result = await user_service.update_user(str(user_id), data)
    return success_response(data=result, message="User updated", request_id=request_id)


@router.delete("/{user_id}")
async def delete_user(
    user_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """删除用户"""
    user_service = UserService(db)
    await user_service.delete_user(str(user_id))
    return success_response(message="User deleted", request_id=request_id)


@router.post("/{user_id}/roles")
async def assign_roles(
    user_id: UUID,
    role_ids: List[UUID],
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """分配角色"""
    user_service = UserService(db)
    await user_service.assign_roles(str(user_id), [str(r) for r in role_ids])
    return success_response(message="Roles assigned", request_id=request_id)
