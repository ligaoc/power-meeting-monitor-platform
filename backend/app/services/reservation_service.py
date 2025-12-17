"""
预定服务
"""
from typing import Optional, List, Tuple
from datetime import datetime, date
from supabase import Client

from app.core.exceptions import NotFoundError, ConflictError
from app.schemas.reservation import ReservationCreate, ReservationUpdate


class ReservationService:
    def __init__(self, db: Client):
        self.db = db

    async def check_conflict(
        self, room_id: str, start_time: datetime, end_time: datetime,
        exclude_id: Optional[str] = None
    ) -> List[dict]:
        """检查时间冲突"""
        query = self.db.table("reservations").select("*").eq("meeting_room_id", room_id).neq("status", "cancelled")
        query = query.lt("start_time", end_time.isoformat()).gt("end_time", start_time.isoformat())
        
        if exclude_id:
            query = query.neq("id", exclude_id)
        
        result = query.execute()
        return result.data or []

    async def list_reservations(
        self, page: int = 1, page_size: int = 20,
        room_id: Optional[str] = None, start_date: Optional[date] = None,
        end_date: Optional[date] = None, status: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("reservations").select("*", count="exact")
        
        if room_id:
            query = query.eq("meeting_room_id", room_id)
        if start_date:
            query = query.gte("start_time", start_date.isoformat())
        if end_date:
            query = query.lte("end_time", end_date.isoformat())
        if status:
            query = query.eq("status", status)
        
        offset = (page - 1) * page_size
        result = query.order("start_time", desc=True).range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_reservation(self, data: ReservationCreate, creator_id: str) -> dict:
        # 检查冲突
        conflicts = await self.check_conflict(str(data.meeting_room_id), data.start_time, data.end_time)
        if conflicts:
            raise ConflictError("Time slot is already booked", {"conflicts": conflicts})
        
        reservation_data = data.model_dump(exclude={"participants"})
        reservation_data["creator_id"] = creator_id
        reservation_data["status"] = "confirmed"
        reservation_data["start_time"] = data.start_time.isoformat()
        reservation_data["end_time"] = data.end_time.isoformat()
        
        result = self.db.table("reservations").insert(reservation_data).execute()
        return result.data[0] if result.data else {}

    async def get_reservation(self, reservation_id: str) -> dict:
        result = self.db.table("reservations").select("*").eq("id", reservation_id).single().execute()
        if not result.data:
            raise NotFoundError("Reservation", reservation_id)
        return result.data

    async def update_reservation(self, reservation_id: str, data: ReservationUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True, exclude={"participants"})
        if "start_time" in update_data:
            update_data["start_time"] = update_data["start_time"].isoformat()
        if "end_time" in update_data:
            update_data["end_time"] = update_data["end_time"].isoformat()
        
        result = self.db.table("reservations").update(update_data).eq("id", reservation_id).execute()
        if not result.data:
            raise NotFoundError("Reservation", reservation_id)
        return result.data[0]

    async def cancel_reservation(self, reservation_id: str, user_id: str) -> bool:
        self.db.table("reservations").update({"status": "cancelled"}).eq("id", reservation_id).execute()
        return True

    async def get_calendar(self, room_id: Optional[str], year: int, month: int) -> List[dict]:
        start_date = date(year, month, 1)
        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)
        
        query = self.db.table("reservations").select("*").gte("start_time", start_date.isoformat()).lt("end_time", end_date.isoformat()).neq("status", "cancelled")
        
        if room_id:
            query = query.eq("meeting_room_id", room_id)
        
        result = query.execute()
        return result.data or []
