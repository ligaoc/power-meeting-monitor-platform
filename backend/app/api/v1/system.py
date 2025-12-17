"""
系统管理API
"""
from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user, require_roles
from app.schemas.response import success_response, paginated_response
from app.services.system_service import SystemService

router = APIRouter()


@router.get("/departments")
async def get_department_tree(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取部门树"""
    service = SystemService(db)
    result = await service.get_department_tree()
    return success_response(data=result, request_id=request_id)


@router.post("/departments")
async def create_department(
    data: dict,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(require_roles("admin")),
    db = Depends(get_db)
):
    """创建部门"""
    service = SystemService(db)
    result = await service.create_department(data)
    return success_response(data=result, message="Department created", request_id=request_id)
