"""
摄像头管理API
"""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.camera import CameraCreate, CameraUpdate
from app.services.camera_service import CameraService

router = APIRouter()


@router.get("")
async def list_cameras(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    room_id: Optional[UUID] = None,
    status: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取摄像头列表"""
    service = CameraService(db)
    items, total = await service.list_cameras(
        page=page, page_size=page_size,
        room_id=str(room_id) if room_id else None,
        status=status
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_camera(
    data: CameraCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建摄像头"""
    service = CameraService(db)
    result = await service.create_camera(data)
    return success_response(data=result, message="Camera created", request_id=request_id)


@router.get("/{camera_id}")
async def get_camera(
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取摄像头详情"""
    service = CameraService(db)
    result = await service.get_camera(str(camera_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{camera_id}")
async def update_camera(
    camera_id: UUID,
    data: CameraUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新摄像头"""
    service = CameraService(db)
    result = await service.update_camera(str(camera_id), data)
    return success_response(data=result, message="Camera updated", request_id=request_id)


@router.delete("/{camera_id}")
async def delete_camera(
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除摄像头"""
    service = CameraService(db)
    await service.delete_camera(str(camera_id))
    return success_response(message="Camera deleted", request_id=request_id)


@router.post("/{camera_id}/test")
async def test_camera_connection(
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """测试摄像头连接"""
    service = CameraService(db)
    result = await service.test_connection(str(camera_id))
    return success_response(data=result, request_id=request_id)


@router.get("/status/all")
async def get_all_camera_status(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取所有摄像头状态"""
    service = CameraService(db)
    result = await service.get_all_status()
    return success_response(data=result, request_id=request_id)
