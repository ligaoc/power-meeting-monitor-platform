"""
Supabase客户端配置
"""
from functools import lru_cache
from typing import Optional
from supabase import create_client, Client
from app.config import settings


class SupabaseClient:
    """Supabase客户端封装"""
    _client: Optional[Client] = None
    _admin_client: Optional[Client] = None

    @classmethod
    def get_client(cls) -> Client:
        """获取Supabase客户端（使用anon key）"""
        if cls._client is None:
            if not settings.SUPABASE_URL or not settings.SUPABASE_KEY:
                raise ValueError("Supabase URL and Key must be configured")
            cls._client = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        return cls._client

    @classmethod
    def get_admin_client(cls) -> Client:
        """获取Supabase管理客户端（使用service key）"""
        if cls._admin_client is None:
            if not settings.SUPABASE_URL or not settings.SUPABASE_SERVICE_KEY:
                raise ValueError("Supabase URL and Service Key must be configured")
            cls._admin_client = create_client(settings.SUPABASE_URL, settings.SUPABASE_SERVICE_KEY)
        return cls._admin_client


@lru_cache()
def get_supabase() -> Client:
    """获取Supabase客户端依赖"""
    return SupabaseClient.get_client()


@lru_cache()
def get_supabase_admin() -> Client:
    """获取Supabase管理客户端依赖"""
    return SupabaseClient.get_admin_client()
