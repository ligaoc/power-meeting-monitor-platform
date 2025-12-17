"""
统一响应格式
"""
from typing import Optional, Any, List, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar('T')


class ErrorDetail(BaseModel):
    """错误详情"""
    field: Optional[str] = None
    message: str


class BaseResponse(BaseModel):
    """基础响应"""
    success: bool
    message: str = "Success"
    request_id: str = ""


class SuccessResponse(BaseResponse, Generic[T]):
    """成功响应"""
    success: bool = True
    data: Optional[T] = None


class ErrorResponse(BaseResponse):
    """错误响应"""
    success: bool = False
    code: str
    errors: Optional[List[ErrorDetail]] = None


class PaginatedData(BaseModel, Generic[T]):
    """分页数据"""
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int


class PaginatedResponse(BaseResponse, Generic[T]):
    """分页响应"""
    success: bool = True
    data: Optional[PaginatedData[T]] = None


def success_response(
    data: Any = None, 
    message: str = "Success",
    request_id: str = ""
) -> dict:
    """构建成功响应"""
    return {
        "success": True,
        "message": message,
        "data": data,
        "request_id": request_id
    }


def error_response(
    code: str,
    message: str,
    request_id: str = "",
    errors: Optional[List[dict]] = None
) -> dict:
    """构建错误响应"""
    return {
        "success": False,
        "code": code,
        "message": message,
        "request_id": request_id,
        "errors": errors
    }


def paginated_response(
    items: List[Any],
    total: int,
    page: int,
    page_size: int,
    request_id: str = ""
) -> dict:
    """构建分页响应"""
    total_pages = (total + page_size - 1) // page_size if page_size > 0 else 0
    return {
        "success": True,
        "message": "Success",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages
        },
        "request_id": request_id
    }
