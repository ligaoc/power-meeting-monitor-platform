"""
统计服务
"""
from typing import Optional, List
from datetime import date, timedelta
from supabase import Client


class StatisticsService:
    def __init__(self, db: Client):
        self.db = db

    async def get_dashboard_stats(self) -> dict:
        """获取仪表板统计"""
        employees = self.db.table("employees").select("id", count="exact").execute()
        rooms = self.db.table("meeting_rooms").select("id", count="exact").eq("is_active", True).execute()
        today = date.today().isoformat()
        meetings = self.db.table("reservations").select("id", count="exact").gte("start_time", today).execute()
        violations = self.db.table("violations").select("id", count="exact").eq("status", "pending").execute()
        
        return {
            "employee_count": employees.count or 0,
            "room_count": rooms.count or 0,
            "today_meetings": meetings.count or 0,
            "pending_violations": violations.count or 0
        }

    async def get_personnel_stats(self, dimension: str) -> dict:
        """获取人员统计"""
        if dimension == "department":
            result = self.db.table("employees").select("department_id").execute()
            data = result.data or []
            by_dept = {}
            for item in data:
                dept = item.get("department_id") or "unassigned"
                by_dept[dept] = by_dept.get(dept, 0) + 1
            return {"dimension": dimension, "data": by_dept}
        return {"dimension": dimension, "data": {}}

    async def get_meeting_room_stats(self, start_date: Optional[date], end_date: Optional[date]) -> dict:
        """获取会议室使用统计"""
        query = self.db.table("reservations").select("meeting_room_id")
        if start_date:
            query = query.gte("start_time", start_date.isoformat())
        if end_date:
            query = query.lte("end_time", end_date.isoformat())
        
        result = query.execute()
        data = result.data or []
        
        by_room = {}
        for item in data:
            room = item.get("meeting_room_id")
            if room:
                by_room[room] = by_room.get(room, 0) + 1
        
        return {"total_reservations": len(data), "by_room": by_room}

    async def get_training_stats(self, year: Optional[int], month: Optional[int]) -> dict:
        """获取培训统计"""
        query = self.db.table("training_plans").select("status")
        result = query.execute()
        data = result.data or []
        
        by_status = {}
        for item in data:
            status = item.get("status", "unknown")
            by_status[status] = by_status.get(status, 0) + 1
        
        return {"total": len(data), "by_status": by_status}

    async def get_violation_stats(self, start_date: Optional[date], end_date: Optional[date], dimension: str) -> dict:
        """获取违规统计"""
        query = self.db.table("violations").select("violation_type, meeting_room_id, captured_at")
        if start_date:
            query = query.gte("captured_at", start_date.isoformat())
        if end_date:
            query = query.lte("captured_at", end_date.isoformat())
        
        result = query.execute()
        data = result.data or []
        
        stats = {}
        for item in data:
            if dimension == "type":
                key = item.get("violation_type", "unknown")
            elif dimension == "room":
                key = item.get("meeting_room_id", "unknown")
            else:
                key = item.get("captured_at", "unknown")[:10]
            stats[key] = stats.get(key, 0) + 1
        
        return {"dimension": dimension, "data": stats}

    async def get_certificate_stats(self) -> dict:
        """获取证书统计"""
        result = self.db.table("certificates").select("status").execute()
        data = result.data or []
        
        by_status = {}
        for item in data:
            status = item.get("status", "unknown")
            by_status[status] = by_status.get(status, 0) + 1
        
        return {"total": len(data), "by_status": by_status}

    async def get_trend_data(self, metric: str, period: str, count: int) -> List[dict]:
        """获取趋势数据"""
        return [{"date": f"2024-{i:02d}", "value": i * 10} for i in range(1, min(count + 1, 13))]
