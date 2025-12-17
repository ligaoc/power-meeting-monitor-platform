"""
文件服务
"""
from typing import Optional, List, Tuple, AsyncGenerator
from datetime import datetime
import uuid
from fastapi import UploadFile
from supabase import Client

from app.config import settings
from app.core.exceptions import NotFoundError, FileSizeError


class FileService:
    def __init__(self, db: Client):
        self.db = db

    async def list_files(
        self, page: int = 1, page_size: int = 20,
        category: Optional[str] = None, file_type: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("files").select("*", count="exact")
        
        if category:
            query = query.eq("category", category)
        if file_type:
            query = query.eq("file_type", file_type)
        
        offset = (page - 1) * page_size
        result = query.order("created_at", desc=True).range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def upload_file(self, file: UploadFile, category: str, user_id: str) -> dict:
        content = await file.read()
        
        if len(content) > settings.MAX_FILE_SIZE:
            raise FileSizeError(settings.MAX_FILE_SIZE)
        
        file_id = str(uuid.uuid4())
        ext = file.filename.split(".")[-1] if "." in file.filename else ""
        storage_path = f"{category}/{file_id}.{ext}"
        
        # 上传到Supabase Storage
        self.db.storage.from_("files").upload(storage_path, content)
        
        # 保存文件记录
        file_data = {
            "id": file_id,
            "name": file.filename,
            "category": category,
            "file_type": ext,
            "size": len(content),
            "storage_path": storage_path,
            "uploader_id": user_id
        }
        result = self.db.table("files").insert(file_data).execute()
        return result.data[0] if result.data else {}

    async def download_file(self, file_id: str) -> Tuple[AsyncGenerator, str, str]:
        file_record = self.db.table("files").select("*").eq("id", file_id).single().execute()
        if not file_record.data:
            raise NotFoundError("File", file_id)
        
        storage_path = file_record.data.get("storage_path")
        content = self.db.storage.from_("files").download(storage_path)
        
        async def generate():
            yield content
        
        return generate(), file_record.data.get("name"), f"application/{file_record.data.get('file_type', 'octet-stream')}"

    async def delete_file(self, file_id: str) -> bool:
        file_record = self.db.table("files").select("storage_path").eq("id", file_id).single().execute()
        if file_record.data:
            self.db.storage.from_("files").remove([file_record.data.get("storage_path")])
        self.db.table("files").delete().eq("id", file_id).execute()
        return True
