"""
第三方管理API
"""
from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, Query, UploadFile, File

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.third_party import CompanyCreate, CompanyUpdate, PersonnelCreate, PersonnelUpdate
from app.services.third_party_service import ThirdPartyService

router = APIRouter()


# 企业管理
@router.get("/companies")
async def list_companies(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    keyword: Optional[str] = None,
    company_type: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取第三方企业列表"""
    service = ThirdPartyService(db)
    items, total = await service.list_companies(
        page=page, page_size=page_size, keyword=keyword, company_type=company_type
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("/companies")
async def create_company(
    data: CompanyCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建第三方企业"""
    service = ThirdPartyService(db)
    result = await service.create_company(data)
    return success_response(data=result, message="Company created", request_id=request_id)


@router.get("/companies/{company_id}")
async def get_company(
    company_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取企业详情"""
    service = ThirdPartyService(db)
    result = await service.get_company(str(company_id))
    return success_response(data=result, request_id=request_id)


@router.put("/companies/{company_id}")
async def update_company(
    company_id: UUID,
    data: CompanyUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新企业"""
    service = ThirdPartyService(db)
    result = await service.update_company(str(company_id), data)
    return success_response(data=result, message="Company updated", request_id=request_id)


@router.delete("/companies/{company_id}")
async def delete_company(
    company_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除企业"""
    service = ThirdPartyService(db)
    await service.delete_company(str(company_id))
    return success_response(message="Company deleted", request_id=request_id)


# 人员管理
@router.get("/personnel")
async def list_personnel(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    company_id: Optional[UUID] = None,
    position_id: Optional[UUID] = None,
    keyword: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取第三方人员列表"""
    service = ThirdPartyService(db)
    items, total = await service.list_personnel(
        page=page, page_size=page_size,
        company_id=str(company_id) if company_id else None,
        position_id=str(position_id) if position_id else None,
        keyword=keyword
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("/personnel")
async def create_personnel(
    data: PersonnelCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建第三方人员"""
    service = ThirdPartyService(db)
    result = await service.create_personnel(data)
    return success_response(data=result, message="Personnel created", request_id=request_id)


@router.put("/personnel/{personnel_id}")
async def update_personnel(
    personnel_id: UUID,
    data: PersonnelUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新人员"""
    service = ThirdPartyService(db)
    result = await service.update_personnel(str(personnel_id), data)
    return success_response(data=result, message="Personnel updated", request_id=request_id)


@router.delete("/personnel/{personnel_id}")
async def delete_personnel(
    personnel_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除人员"""
    service = ThirdPartyService(db)
    await service.delete_personnel(str(personnel_id))
    return success_response(message="Personnel deleted", request_id=request_id)


@router.post("/import")
async def import_third_party(
    file: UploadFile = File(...),
    type: str = Query(..., regex="^(company|personnel)$"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """批量导入"""
    service = ThirdPartyService(db)
    result = await service.import_data(file, type)
    return success_response(data=result, message="Import completed", request_id=request_id)
