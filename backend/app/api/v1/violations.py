"""
违规事件API
"""
from typing import Optional, List
from uuid import UUID
from datetime import date
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.violation import ViolationCreate, ViolationProcess
from app.services.violation_service import ViolationService

router = APIRouter()


@router.get("")
async def list_violations(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    room_id: Optional[UUID] = None,
    camera_id: Optional[UUID] = None,
    violation_type: Optional[str] = None,
    status: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取违规事件列表"""
    service = ViolationService(db)
    items, total = await service.list_violations(
        page=page, page_size=page_size,
        room_id=str(room_id) if room_id else None,
        camera_id=str(camera_id) if camera_id else None,
        violation_type=violation_type, status=status,
        start_date=start_date, end_date=end_date
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.get("/statistics")
async def get_violation_statistics(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    room_id: Optional[UUID] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取违规统计"""
    service = ViolationService(db)
    result = await service.get_statistics(
        start_date=start_date, end_date=end_date,
        room_id=str(room_id) if room_id else None
    )
    return success_response(data=result, request_id=request_id)


@router.get("/{violation_id}")
async def get_violation(
    violation_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取违规事件详情"""
    service = ViolationService(db)
    result = await service.get_violation(str(violation_id))
    return success_response(data=result, request_id=request_id)


@router.post("/{violation_id}/process")
async def process_violation(
    violation_id: UUID,
    data: ViolationProcess,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """处理违规事件"""
    service = ViolationService(db)
    result = await service.process_violation(
        str(violation_id), data, current_user["id"]
    )
    return success_response(data=result, message="Violation processed", request_id=request_id)


@router.post("/export")
async def export_violations(
    violation_ids: List[UUID],
    format: str = Query("excel", regex="^(excel|pdf)$"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """导出违规报告"""
    service = ViolationService(db)
    result = await service.export_report([str(v) for v in violation_ids], format)
    return success_response(data=result, request_id=request_id)
