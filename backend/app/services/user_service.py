"""
用户服务
"""
from typing import Optional, List, Tuple
from passlib.context import CryptContext
from supabase import Client

from app.core.exceptions import NotFoundError, ConflictError
from app.schemas.user import UserCreate, UserUpdate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService:
    def __init__(self, db: Client):
        self.db = db

    async def list_users(
        self, page: int = 1, page_size: int = 20,
        keyword: Optional[str] = None, is_active: Optional[bool] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("users").select("*", count="exact")
        
        if keyword:
            query = query.or_(f"username.ilike.%{keyword}%,email.ilike.%{keyword}%")
        if is_active is not None:
            query = query.eq("is_active", is_active)
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_user(self, data: UserCreate) -> dict:
        # 检查邮箱是否已存在
        existing = self.db.table("users").select("id").eq("email", data.email).execute()
        if existing.data:
            raise ConflictError(f"Email {data.email} already exists")
        
        user_data = {
            "email": data.email,
            "username": data.username,
            "password_hash": pwd_context.hash(data.password),
            "is_active": True
        }
        result = self.db.table("users").insert(user_data).execute()
        return result.data[0] if result.data else {}

    async def get_user(self, user_id: str) -> dict:
        result = self.db.table("users").select("*").eq("id", user_id).single().execute()
        if not result.data:
            raise NotFoundError("User", user_id)
        return result.data

    async def update_user(self, user_id: str, data: UserUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        if not update_data:
            return await self.get_user(user_id)
        
        result = self.db.table("users").update(update_data).eq("id", user_id).execute()
        if not result.data:
            raise NotFoundError("User", user_id)
        return result.data[0]

    async def delete_user(self, user_id: str) -> bool:
        self.db.table("users").delete().eq("id", user_id).execute()
        return True

    async def assign_roles(self, user_id: str, role_ids: List[str]) -> bool:
        # 删除现有角色
        self.db.table("user_roles").delete().eq("user_id", user_id).execute()
        # 添加新角色
        if role_ids:
            role_data = [{"user_id": user_id, "role_id": rid} for rid in role_ids]
            self.db.table("user_roles").insert(role_data).execute()
        return True
