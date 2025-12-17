"""
用户模型定义
Supabase表: users, roles, permissions, user_roles
"""
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class User:
    """用户模型"""
    id: UUID
    email: str
    password_hash: str
    username: str
    is_active: bool
    created_at: datetime
    last_login: Optional[datetime]
    roles: List[str]


class Role:
    """角色模型"""
    id: UUID
    name: str
    code: str
    description: Optional[str]
    is_active: bool


class Permission:
    """权限模型"""
    id: UUID
    name: str
    code: str
    resource: str
    action: str
