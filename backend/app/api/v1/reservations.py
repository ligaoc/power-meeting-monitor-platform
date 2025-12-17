"""
会议预定API
"""
from typing import Optional
from uuid import UUID
from datetime import datetime, date
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.reservation import ReservationCreate, ReservationUpdate
from app.services.reservation_service import ReservationService

router = APIRouter()


@router.get("")
async def list_reservations(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    room_id: Optional[UUID] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    status: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取预定列表"""
    service = ReservationService(db)
    items, total = await service.list_reservations(
        page=page, page_size=page_size,
        room_id=str(room_id) if room_id else None,
        start_date=start_date, end_date=end_date, status=status
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_reservation(
    data: ReservationCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建预定"""
    service = ReservationService(db)
    result = await service.create_reservation(data, current_user["id"])
    return success_response(data=result, message="Reservation created", request_id=request_id)


@router.get("/calendar")
async def get_calendar(
    room_id: Optional[UUID] = None,
    year: int = Query(...),
    month: int = Query(..., ge=1, le=12),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取日历视图"""
    service = ReservationService(db)
    result = await service.get_calendar(
        room_id=str(room_id) if room_id else None,
        year=year, month=month
    )
    return success_response(data=result, request_id=request_id)


@router.get("/{reservation_id}")
async def get_reservation(
    reservation_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取预定详情"""
    service = ReservationService(db)
    result = await service.get_reservation(str(reservation_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{reservation_id}")
async def update_reservation(
    reservation_id: UUID,
    data: ReservationUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新预定"""
    service = ReservationService(db)
    result = await service.update_reservation(str(reservation_id), data)
    return success_response(data=result, message="Reservation updated", request_id=request_id)


@router.post("/{reservation_id}/cancel")
async def cancel_reservation(
    reservation_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """取消预定"""
    service = ReservationService(db)
    await service.cancel_reservation(str(reservation_id), current_user["id"])
    return success_response(message="Reservation cancelled", request_id=request_id)


@router.get("/{reservation_id}/check-conflict")
async def check_conflict(
    room_id: UUID,
    start_time: datetime,
    end_time: datetime,
    exclude_id: Optional[UUID] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """检查时间冲突"""
    service = ReservationService(db)
    conflicts = await service.check_conflict(
        str(room_id), start_time, end_time,
        str(exclude_id) if exclude_id else None
    )
    return success_response(data={"has_conflict": len(conflicts) > 0, "conflicts": conflicts}, request_id=request_id)
