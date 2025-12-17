"""
证书管理API
"""
from typing import Optional, List
from uuid import UUID
from datetime import date
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.schemas.certificate import CertificateCreate, CertificateUpdate
from app.services.certificate_service import CertificateService

router = APIRouter()


@router.get("")
async def list_certificates(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    employee_id: Optional[UUID] = None,
    category_id: Optional[UUID] = None,
    status: Optional[str] = None,
    expiring_days: Optional[int] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取证书列表"""
    service = CertificateService(db)
    items, total = await service.list_certificates(
        page=page, page_size=page_size,
        employee_id=str(employee_id) if employee_id else None,
        category_id=str(category_id) if category_id else None,
        status=status, expiring_days=expiring_days
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("")
async def create_certificate(
    data: CertificateCreate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """创建证书"""
    service = CertificateService(db)
    result = await service.create_certificate(data)
    return success_response(data=result, message="Certificate created", request_id=request_id)


@router.get("/expiring")
async def get_expiring_certificates(
    days: int = Query(30, ge=1, le=365),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取即将到期证书"""
    service = CertificateService(db)
    result = await service.get_expiring_certificates(days)
    return success_response(data=result, request_id=request_id)


@router.get("/{certificate_id}")
async def get_certificate(
    certificate_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取证书详情"""
    service = CertificateService(db)
    result = await service.get_certificate(str(certificate_id))
    return success_response(data=result, request_id=request_id)


@router.put("/{certificate_id}")
async def update_certificate(
    certificate_id: UUID,
    data: CertificateUpdate,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """更新证书"""
    service = CertificateService(db)
    result = await service.update_certificate(str(certificate_id), data)
    return success_response(data=result, message="Certificate updated", request_id=request_id)


@router.delete("/{certificate_id}")
async def delete_certificate(
    certificate_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除证书"""
    service = CertificateService(db)
    await service.delete_certificate(str(certificate_id))
    return success_response(message="Certificate deleted", request_id=request_id)


@router.post("/export")
async def export_certificates(
    certificate_ids: Optional[List[UUID]] = None,
    format: str = Query("excel", regex="^(excel|pdf)$"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """导出证书"""
    service = CertificateService(db)
    ids = [str(c) for c in certificate_ids] if certificate_ids else None
    result = await service.export_certificates(ids, format)
    return success_response(data=result, request_id=request_id)
