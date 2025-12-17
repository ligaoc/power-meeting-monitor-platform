"""
API依赖注入
"""
from typing import Optional, Generator
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from supabase import Client

from app.config import settings
from app.core.supabase import get_supabase
from app.core.exceptions import AuthenticationError, AuthorizationError


security = HTTPBearer(auto_error=False)


async def get_request_id(request: Request) -> str:
    """获取请求ID"""
    return getattr(request.state, 'request_id', '')


async def get_db() -> Client:
    """获取数据库客户端"""
    return get_supabase()


async def get_current_user_optional(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Client = Depends(get_db)
) -> Optional[dict]:
    """获取当前用户（可选）"""
    if not credentials:
        return None
    
    try:
        token = credentials.credentials
        payload = jwt.decode(
            token, 
            settings.JWT_SECRET_KEY, 
            algorithms=[settings.JWT_ALGORITHM]
        )
        user_id = payload.get("sub")
        if not user_id:
            return None
        
        # 从Supabase获取用户信息
        result = db.table("users").select("*").eq("id", user_id).single().execute()
        if result.data:
            return result.data
        return None
    except JWTError:
        return None
    except Exception:
        return None


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Client = Depends(get_db)
) -> dict:
    """获取当前用户（必须）"""
    if not credentials:
        raise AuthenticationError("Missing authentication token")
    
    try:
        token = credentials.credentials
        payload = jwt.decode(
            token, 
            settings.JWT_SECRET_KEY, 
            algorithms=[settings.JWT_ALGORITHM]
        )
        user_id = payload.get("sub")
        if not user_id:
            raise AuthenticationError("Invalid token payload")
        
        # 从Supabase获取用户信息
        result = db.table("users").select("*").eq("id", user_id).single().execute()
        if not result.data:
            raise AuthenticationError("User not found")
        
        if not result.data.get("is_active", True):
            raise AuthenticationError("User is disabled")
        
        return result.data
    except JWTError as e:
        raise AuthenticationError(f"Invalid token: {str(e)}")
    except AuthenticationError:
        raise
    except Exception as e:
        raise AuthenticationError(f"Authentication failed: {str(e)}")


async def get_current_active_user(
    current_user: dict = Depends(get_current_user)
) -> dict:
    """获取当前活跃用户"""
    if not current_user.get("is_active", True):
        raise AuthorizationError("User is disabled")
    return current_user


def require_roles(*roles: str):
    """角色权限检查装饰器"""
    async def role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        user_roles = current_user.get("roles", [])
        if not any(role in user_roles for role in roles):
            raise AuthorizationError(f"Required roles: {', '.join(roles)}")
        return current_user
    return role_checker


def require_permissions(*permissions: str):
    """权限检查装饰器"""
    async def permission_checker(current_user: dict = Depends(get_current_user)) -> dict:
        user_permissions = current_user.get("permissions", [])
        if not all(perm in user_permissions for perm in permissions):
            raise AuthorizationError(f"Required permissions: {', '.join(permissions)}")
        return current_user
    return permission_checker
