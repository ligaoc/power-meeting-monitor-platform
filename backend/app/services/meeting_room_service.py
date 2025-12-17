"""
会议室服务
"""
from typing import Optional, List, Tuple
from supabase import Client

from app.core.exceptions import NotFoundError, ConflictError
from app.schemas.meeting_room import MeetingRoomCreate, MeetingRoomUpdate


class MeetingRoomService:
    def __init__(self, db: Client):
        self.db = db

    async def list_rooms(
        self, page: int = 1, page_size: int = 20,
        keyword: Optional[str] = None, department_id: Optional[str] = None,
        is_active: Optional[bool] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("meeting_rooms").select("*", count="exact")
        
        if keyword:
            query = query.or_(f"name.ilike.%{keyword}%,code.ilike.%{keyword}%")
        if department_id:
            query = query.eq("department_id", department_id)
        if is_active is not None:
            query = query.eq("is_active", is_active)
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_room(self, data: MeetingRoomCreate) -> dict:
        # 检查编码是否已存在
        existing = self.db.table("meeting_rooms").select("id").eq("code", data.code).execute()
        if existing.data:
            raise ConflictError(f"Room code {data.code} already exists")
        
        room_data = data.model_dump()
        room_data["is_active"] = True
        result = self.db.table("meeting_rooms").insert(room_data).execute()
        return result.data[0] if result.data else {}

    async def get_room(self, room_id: str) -> dict:
        result = self.db.table("meeting_rooms").select("*, cameras(*)").eq("id", room_id).single().execute()
        if not result.data:
            raise NotFoundError("Meeting room", room_id)
        return result.data

    async def update_room(self, room_id: str, data: MeetingRoomUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        if not update_data:
            return await self.get_room(room_id)
        
        result = self.db.table("meeting_rooms").update(update_data).eq("id", room_id).execute()
        if not result.data:
            raise NotFoundError("Meeting room", room_id)
        return result.data[0]

    async def delete_room(self, room_id: str) -> bool:
        # 级联删除：先删除关联的预定和摄像头关联
        self.db.table("reservations").delete().eq("meeting_room_id", room_id).execute()
        self.db.table("cameras").update({"meeting_room_id": None}).eq("meeting_room_id", room_id).execute()
        self.db.table("meeting_rooms").delete().eq("id", room_id).execute()
        return True

    async def associate_camera(self, room_id: str, camera_id: str) -> bool:
        self.db.table("cameras").update({"meeting_room_id": room_id}).eq("id", camera_id).execute()
        return True
