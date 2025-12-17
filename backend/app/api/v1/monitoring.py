"""
实时监控API
"""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response
from app.services.monitoring_service import MonitoringService

router = APIRouter()


@router.get("/stream/{camera_id}")
async def get_video_stream(
    camera_id: UUID,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取视频流"""
    service = MonitoringService(db)
    stream = await service.get_stream(str(camera_id))
    return StreamingResponse(
        stream,
        media_type="multipart/x-mixed-replace; boundary=frame"
    )


@router.get("/rooms/{room_id}/live")
async def get_room_live_status(
    room_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取会议室实时状态"""
    service = MonitoringService(db)
    result = await service.get_room_status(str(room_id))
    return success_response(data=result, request_id=request_id)


@router.post("/detection/start/{camera_id}")
async def start_detection(
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """启动AI检测"""
    service = MonitoringService(db)
    await service.start_detection(str(camera_id))
    return success_response(message="Detection started", request_id=request_id)


@router.post("/detection/stop/{camera_id}")
async def stop_detection(
    camera_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """停止AI检测"""
    service = MonitoringService(db)
    await service.stop_detection(str(camera_id))
    return success_response(message="Detection stopped", request_id=request_id)


@router.get("/detection/status")
async def get_detection_status(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取检测状态"""
    service = MonitoringService(db)
    result = await service.get_detection_status()
    return success_response(data=result, request_id=request_id)
