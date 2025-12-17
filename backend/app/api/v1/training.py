"""
培训管理API
"""
from typing import Optional, List
from uuid import UUID
from datetime import date
from fastapi import APIRouter, Depends, Query, UploadFile, File

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.training import TrainingPlanCreate, TrainingPlanUpdate, TrainingRecordCreate
from app.services.training_service import TrainingService

router = APIRouter()


@router.get("/plans")
async def list_training_plans(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category_id: Optional[UUID] = None,
    status: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取培训计划列表"""
    service = TrainingService(db)
    items, total = await service.list_plans(
        page=page, page_size=page_size,
        category_id=str(category_id) if category_id else None,
        status=status, start_date=start_date, end_date=end_date
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("/plans")
async def create_training_plan(
    data: TrainingPlanCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建培训计划"""
    service = TrainingService(db)
    result = await service.create_plan(data, current_user["id"])
    return success_response(data=result, message="Training plan created", request_id=request_id)


@router.get("/plans/{plan_id}")
async def get_training_plan(
    plan_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取培训计划详情"""
    service = TrainingService(db)
    result = await service.get_plan(str(plan_id))
    return success_response(data=result, request_id=request_id)


@router.put("/plans/{plan_id}")
async def update_training_plan(
    plan_id: UUID,
    data: TrainingPlanUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新培训计划"""
    service = TrainingService(db)
    result = await service.update_plan(str(plan_id), data)
    return success_response(data=result, message="Training plan updated", request_id=request_id)


@router.delete("/plans/{plan_id}")
async def delete_training_plan(
    plan_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除培训计划"""
    service = TrainingService(db)
    await service.delete_plan(str(plan_id))
    return success_response(message="Training plan deleted", request_id=request_id)


@router.post("/plans/{plan_id}/records")
async def create_training_record(
    plan_id: UUID,
    data: TrainingRecordCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建培训记录"""
    service = TrainingService(db)
    result = await service.create_record(str(plan_id), data)
    return success_response(data=result, message="Training record created", request_id=request_id)


@router.get("/statistics")
async def get_training_statistics(
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取培训统计"""
    service = TrainingService(db)
    result = await service.get_statistics(start_date=start_date, end_date=end_date)
    return success_response(data=result, request_id=request_id)


@router.get("/materials")
async def list_training_materials(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    keyword: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取培训素材列表"""
    service = TrainingService(db)
    items, total = await service.list_materials(
        page=page, page_size=page_size, category=category, keyword=keyword
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("/materials")
async def upload_training_material(
    file: UploadFile = File(...),
    category: str = Query(...),
    tags: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """上传培训素材"""
    service = TrainingService(db)
    result = await service.upload_material(file, category, tags, current_user["id"])
    return success_response(data=result, message="Material uploaded", request_id=request_id)
