"""
会议室管理API
"""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.meeting_room import MeetingRoomCreate, MeetingRoomUpdate
from app.services.meeting_room_service import MeetingRoomService

router = APIRouter()


@router.get("")
async def list_meeting_rooms(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    department_id: Optional[UUID] = None,
    is_active: Optional[bool] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取会议室列表"""
    service = MeetingRoomService(db)
    items, total = await service.list_rooms(
        page=page, page_size=page_size, keyword=keyword,
        department_id=str(department_id) if department_id else None,
        is_active=is_active
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_meeting_room(
    data: MeetingRoomCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建会议室"""
    service = MeetingRoomService(db)
    result = await service.create_room(data)
    return success_response(data=result, message="Meeting room created", request_id=request_id)


@router.get("/{room_id}")
async def get_meeting_room(
    room_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取会议室详情"""
    service = MeetingRoomService(db)
    result = await service.get_room(str(room_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{room_id}")
async def update_meeting_room(
    room_id: UUID,
    data: MeetingRoomUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新会议室"""
    service = MeetingRoomService(db)
    result = await service.update_room(str(room_id), data)
    return success_response(data=result, message="Meeting room updated", request_id=request_id)


@router.delete("/{room_id}")
async def delete_meeting_room(
    room_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除会议室"""
    service = MeetingRoomService(db)
    await service.delete_room(str(room_id))
    return success_response(message="Meeting room deleted", request_id=request_id)


@router.post("/{room_id}/cameras/{camera_id}")
async def associate_camera(
    room_id: UUID,
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """关联摄像头"""
    service = MeetingRoomService(db)
    await service.associate_camera(str(room_id), str(camera_id))
    return success_response(message="Camera associated", request_id=request_id)
