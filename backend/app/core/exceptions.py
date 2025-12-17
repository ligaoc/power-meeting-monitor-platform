"""
统一异常定义
"""
from typing import Optional, List, Any


class AppException(Exception):
    """应用基础异常"""
    def __init__(
        self, 
        code: str, 
        message: str, 
        status_code: int = 400,
        details: Optional[Any] = None
    ):
        self.code = code
        self.message = message
        self.status_code = status_code
        self.details = details
        super().__init__(message)


class ValidationError(AppException):
    """验证错误"""
    def __init__(self, message: str, field: Optional[str] = None):
        super().__init__("VALIDATION_ERROR", message, 400)
        self.field = field


class NotFoundError(AppException):
    """资源不存在"""
    def __init__(self, resource: str, id: str = ""):
        message = f"{resource} not found" if not id else f"{resource} with id {id} not found"
        super().__init__("NOT_FOUND", message, 404)


class ConflictError(AppException):
    """资源冲突"""
    def __init__(self, message: str, details: Optional[Any] = None):
        super().__init__("CONFLICT", message, 409, details)


class AuthenticationError(AppException):
    """认证错误"""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__("AUTH_ERROR", message, 401)


class AuthorizationError(AppException):
    """授权错误"""
    def __init__(self, message: str = "Permission denied"):
        super().__init__("FORBIDDEN", message, 403)


class DatabaseError(AppException):
    """数据库错误"""
    def __init__(self, message: str = "Database operation failed"):
        super().__init__("DB_ERROR", message, 500)


class ExternalServiceError(AppException):
    """外部服务错误"""
    def __init__(self, service: str, message: str = "Service unavailable"):
        super().__init__("SERVICE_ERROR", f"{service}: {message}", 503)


class FileSizeError(AppException):
    """文件大小超限"""
    def __init__(self, max_size: int):
        super().__init__(
            "FILE_SIZE_ERROR",
            f"File size exceeds maximum limit of {max_size // (1024*1024)}MB",
            400
        )


class StreamConnectionError(AppException):
    """视频流连接错误"""
    def __init__(self, stream_url: str):
        super().__init__("STREAM_ERROR", f"Failed to connect to stream: {stream_url}", 503)


class ModelLoadError(AppException):
    """模型加载错误"""
    def __init__(self, model_path: str):
        super().__init__("MODEL_ERROR", f"Failed to load model: {model_path}", 500)
