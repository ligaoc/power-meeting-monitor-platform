"""
认证服务
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt
from passlib.context import CryptContext
from supabase import Client

from app.config import settings
from app.core.exceptions import AuthenticationError

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    def __init__(self, db: Client):
        self.db = db

    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    def _hash_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def _create_access_token(self, user_id: str, expires_delta: Optional[timedelta] = None) -> str:
        expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
        to_encode = {"sub": user_id, "exp": expire, "type": "access"}
        return jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

    def _create_refresh_token(self, user_id: str) -> str:
        expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode = {"sub": user_id, "exp": expire, "type": "refresh"}
        return jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

    async def login(self, email: str, password: str) -> dict:
        result = self.db.table("users").select("*").eq("email", email).single().execute()
        if not result.data:
            raise AuthenticationError("Invalid email or password")
        
        user = result.data
        if not self._verify_password(password, user.get("password_hash", "")):
            raise AuthenticationError("Invalid email or password")
        
        if not user.get("is_active", True):
            raise AuthenticationError("User account is disabled")
        
        # 更新最后登录时间
        self.db.table("users").update({"last_login": datetime.utcnow().isoformat()}).eq("id", user["id"]).execute()
        
        access_token = self._create_access_token(user["id"])
        refresh_token = self._create_refresh_token(user["id"])
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
            "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            "user": {"id": user["id"], "email": user["email"], "username": user["username"]}
        }

    async def logout(self, user_id: str) -> bool:
        return True

    async def refresh_token(self, refresh_token: str) -> dict:
        try:
            payload = jwt.decode(refresh_token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
            if payload.get("type") != "refresh":
                raise AuthenticationError("Invalid token type")
            
            user_id = payload.get("sub")
            result = self.db.table("users").select("*").eq("id", user_id).single().execute()
            if not result.data or not result.data.get("is_active", True):
                raise AuthenticationError("User not found or disabled")
            
            access_token = self._create_access_token(user_id)
            new_refresh_token = self._create_refresh_token(user_id)
            
            return {
                "access_token": access_token,
                "refresh_token": new_refresh_token,
                "token_type": "bearer",
                "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
            }
        except jwt.JWTError as e:
            raise AuthenticationError(f"Invalid refresh token: {str(e)}")
