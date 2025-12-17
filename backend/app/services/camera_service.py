"""
摄像头服务
"""
from typing import Optional, List, Tuple
import cv2
from supabase import Client

from app.core.exceptions import NotFoundError, ValidationError
from app.schemas.camera import CameraCreate, CameraUpdate


class CameraService:
    def __init__(self, db: Client):
        self.db = db

    async def list_cameras(
        self, page: int = 1, page_size: int = 20,
        room_id: Optional[str] = None, status: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("cameras").select("*", count="exact")
        
        if room_id:
            query = query.eq("meeting_room_id", room_id)
        if status:
            query = query.eq("status", status)
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_camera(self, data: CameraCreate) -> dict:
        camera_data = data.model_dump()
        camera_data["status"] = "offline"
        result = self.db.table("cameras").insert(camera_data).execute()
        return result.data[0] if result.data else {}

    async def get_camera(self, camera_id: str) -> dict:
        result = self.db.table("cameras").select("*").eq("id", camera_id).single().execute()
        if not result.data:
            raise NotFoundError("Camera", camera_id)
        return result.data

    async def update_camera(self, camera_id: str, data: CameraUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        result = self.db.table("cameras").update(update_data).eq("id", camera_id).execute()
        if not result.data:
            raise NotFoundError("Camera", camera_id)
        return result.data[0]

    async def delete_camera(self, camera_id: str) -> bool:
        self.db.table("cameras").delete().eq("id", camera_id).execute()
        return True

    async def test_connection(self, camera_id: str) -> dict:
        camera = await self.get_camera(camera_id)
        stream_url = camera.get("stream_url", "")
        
        try:
            cap = cv2.VideoCapture(stream_url)
            if cap.isOpened():
                ret, _ = cap.read()
                cap.release()
                if ret:
                    self.db.table("cameras").update({"status": "online"}).eq("id", camera_id).execute()
                    return {"connected": True, "status": "online"}
            
            self.db.table("cameras").update({"status": "offline"}).eq("id", camera_id).execute()
            return {"connected": False, "status": "offline", "error": "Cannot read from stream"}
        except Exception as e:
            self.db.table("cameras").update({"status": "error"}).eq("id", camera_id).execute()
            return {"connected": False, "status": "error", "error": str(e)}

    async def get_all_status(self) -> List[dict]:
        result = self.db.table("cameras").select("id, name, status").execute()
        return result.data or []

    async def update_status(self, camera_id: str, status: str) -> bool:
        self.db.table("cameras").update({"status": status}).eq("id", camera_id).execute()
        return True
