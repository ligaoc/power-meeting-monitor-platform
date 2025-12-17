"""
违规事件服务
"""
from typing import Optional, List, Tuple
from datetime import date, datetime
from supabase import Client

from app.core.exceptions import NotFoundError
from app.schemas.violation import ViolationCreate, ViolationProcess


class ViolationService:
    def __init__(self, db: Client):
        self.db = db

    async def list_violations(
        self, page: int = 1, page_size: int = 20,
        room_id: Optional[str] = None, camera_id: Optional[str] = None,
        violation_type: Optional[str] = None, status: Optional[str] = None,
        start_date: Optional[date] = None, end_date: Optional[date] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("violations").select("*", count="exact")
        
        if room_id:
            query = query.eq("meeting_room_id", room_id)
        if camera_id:
            query = query.eq("camera_id", camera_id)
        if violation_type:
            query = query.eq("violation_type", violation_type)
        if status:
            query = query.eq("status", status)
        if start_date:
            query = query.gte("captured_at", start_date.isoformat())
        if end_date:
            query = query.lte("captured_at", end_date.isoformat())
        
        offset = (page - 1) * page_size
        result = query.order("captured_at", desc=True).range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_violation(self, data: ViolationCreate) -> dict:
        violation_data = data.model_dump()
        violation_data["status"] = "pending"
        violation_data["captured_at"] = datetime.utcnow().isoformat()
        result = self.db.table("violations").insert(violation_data).execute()
        return result.data[0] if result.data else {}

    async def get_violation(self, violation_id: str) -> dict:
        result = self.db.table("violations").select("*").eq("id", violation_id).single().execute()
        if not result.data:
            raise NotFoundError("Violation", violation_id)
        return result.data

    async def process_violation(self, violation_id: str, data: ViolationProcess, user_id: str) -> dict:
        update_data = {
            "status": data.status,
            "notes": data.notes,
            "processed_by": user_id,
            "processed_at": datetime.utcnow().isoformat()
        }
        result = self.db.table("violations").update(update_data).eq("id", violation_id).execute()
        if not result.data:
            raise NotFoundError("Violation", violation_id)
        return result.data[0]

    async def get_statistics(
        self, start_date: Optional[date] = None, end_date: Optional[date] = None,
        room_id: Optional[str] = None
    ) -> dict:
        query = self.db.table("violations").select("violation_type, status")
        if start_date:
            query = query.gte("captured_at", start_date.isoformat())
        if end_date:
            query = query.lte("captured_at", end_date.isoformat())
        if room_id:
            query = query.eq("meeting_room_id", room_id)
        
        result = query.execute()
        data = result.data or []
        
        by_type = {}
        by_status = {}
        for item in data:
            vtype = item.get("violation_type", "unknown")
            vstatus = item.get("status", "unknown")
            by_type[vtype] = by_type.get(vtype, 0) + 1
            by_status[vstatus] = by_status.get(vstatus, 0) + 1
        
        return {"total": len(data), "by_type": by_type, "by_status": by_status}

    async def export_report(self, violation_ids: List[str], format: str) -> dict:
        return {"download_url": f"/files/violations_report.{format}", "format": format}
