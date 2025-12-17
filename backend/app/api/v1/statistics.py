"""
统计分析API
"""
from typing import Optional
from datetime import date
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response
from app.services.statistics_service import StatisticsService

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard_statistics(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取仪表板统计数据"""
    service = StatisticsService(db)
    result = await service.get_dashboard_stats()
    return success_response(data=result, request_id=request_id)


@router.get("/personnel")
async def get_personnel_statistics(
    dimension: str = Query("department", regex="^(department|position|level)$"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取人员统计"""
    service = StatisticsService(db)
    result = await service.get_personnel_stats(dimension)
    return success_response(data=result, request_id=request_id)


@router.get("/meeting-rooms")
async def get_meeting_room_statistics(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取会议室使用统计"""
    service = StatisticsService(db)
    result = await service.get_meeting_room_stats(start_date, end_date)
    return success_response(data=result, request_id=request_id)


@router.get("/training")
async def get_training_statistics(
    year: Optional[int] = None,
    month: Optional[int] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取培训统计"""
    service = StatisticsService(db)
    result = await service.get_training_stats(year, month)
    return success_response(data=result, request_id=request_id)


@router.get("/violations")
async def get_violation_statistics(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    dimension: str = Query("type", regex="^(type|room|time)$"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取违规统计"""
    service = StatisticsService(db)
    result = await service.get_violation_stats(start_date, end_date, dimension)
    return success_response(data=result, request_id=request_id)


@router.get("/certificates")
async def get_certificate_statistics(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取证书统计"""
    service = StatisticsService(db)
    result = await service.get_certificate_stats()
    return success_response(data=result, request_id=request_id)


@router.get("/trends")
async def get_trend_data(
    metric: str = Query(..., regex="^(meetings|violations|training)$"),
    period: str = Query("month", regex="^(day|week|month|year)$"),
    count: int = Query(12, ge=1, le=365),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取趋势数据"""
    service = StatisticsService(db)
    result = await service.get_trend_data(metric, period, count)
    return success_response(data=result, request_id=request_id)
