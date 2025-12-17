"""
文件管理API
"""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, UploadFile, File
from fastapi.responses import StreamingResponse

from app.api.deps import get_db, get_request_id, get_current_user
from app.schemas.response import success_response, paginated_response
from app.services.file_service import FileService

router = APIRouter()


@router.get("")
async def list_files(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    file_type: Optional[str] = None,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """获取文件列表"""
    service = FileService(db)
    items, total = await service.list_files(
        page=page, page_size=page_size, category=category, file_type=file_type
    )
    return paginated_response(items, total, page, page_size, request_id)


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    category: str = Query("general"),
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """上传文件"""
    service = FileService(db)
    result = await service.upload_file(file, category, current_user["id"])
    return success_response(data=result, message="File uploaded", request_id=request_id)


@router.get("/{file_id}/download")
async def download_file(
    file_id: UUID,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """下载文件"""
    service = FileService(db)
    file_data, filename, content_type = await service.download_file(str(file_id))
    return StreamingResponse(
        file_data,
        media_type=content_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )


@router.delete("/{file_id}")
async def delete_file(
    file_id: UUID,
    request_id: str = Depends(get_request_id),
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """删除文件"""
    service = FileService(db)
    await service.delete_file(str(file_id))
    return success_response(message="File deleted", request_id=request_id)
