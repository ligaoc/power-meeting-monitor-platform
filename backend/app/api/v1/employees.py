"""
员工档案API
"""
from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, Query, UploadFile, File

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from app.services.employee_service import EmployeeService

router = APIRouter()


@router.get("")
async def list_employees(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    department_id: Optional[UUID] = None,
    keyword: Optional[str] = None,
    position: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取员工列表"""
    service = EmployeeService(db)
    items, total = await service.list_employees(
        page=page, page_size=page_size,
        department_id=str(department_id) if department_id else None,
        keyword=keyword, position=position
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_employee(
    data: EmployeeCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建员工"""
    service = EmployeeService(db)
    result = await service.create_employee(data)
    return success_response(data=result, message="Employee created", request_id=request_id)


@router.get("/directory")
async def get_employee_directory(
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取组织通讯录（树形结构）"""
    service = EmployeeService(db)
    result = await service.get_directory()
    return success_response(data=result, request_id=request_id)


@router.get("/{employee_id}")
async def get_employee(
    employee_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取员工详情"""
    service = EmployeeService(db)
    result = await service.get_employee(str(employee_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{employee_id}")
async def update_employee(
    employee_id: UUID,
    data: EmployeeUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新员工"""
    service = EmployeeService(db)
    result = await service.update_employee(str(employee_id), data)
    return success_response(data=result, message="Employee updated", request_id=request_id)


@router.delete("/{employee_id}")
async def delete_employee(
    employee_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除员工"""
    service = EmployeeService(db)
    await service.delete_employee(str(employee_id))
    return success_response(message="Employee deleted", request_id=request_id)


@router.post("/import")
async def import_employees(
    file: UploadFile = File(...),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """批量导入员工"""
    service = EmployeeService(db)
    result = await service.import_employees(file)
    return success_response(data=result, message="Import completed", request_id=request_id)


@router.post("/export")
async def export_employees(
    employee_ids: Optional[List[UUID]] = None,
    department_id: Optional[UUID] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """导出员工"""
    service = EmployeeService(db)
    ids = [str(e) for e in employee_ids] if employee_ids else None
    result = await service.export_employees(
        ids, str(department_id) if department_id else None
    )
    return success_response(data=result, request_id=request_id)
