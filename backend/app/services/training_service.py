"""
培训服务
"""
from typing import Optional, List, Tuple
from datetime import date
from fastapi import UploadFile
from supabase import Client

from app.core.exceptions import NotFoundError
from app.schemas.training import TrainingPlanCreate, TrainingPlanUpdate, TrainingRecordCreate


class TrainingService:
    def __init__(self, db: Client):
        self.db = db

    async def list_plans(
        self, page: int = 1, page_size: int = 20,
        category_id: Optional[str] = None, status: Optional[str] = None,
        start_date: Optional[date] = None, end_date: Optional[date] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("training_plans").select("*", count="exact")
        
        if category_id:
            query = query.eq("category_id", category_id)
        if status:
            query = query.eq("status", status)
        if start_date:
            query = query.gte("start_time", start_date.isoformat())
        if end_date:
            query = query.lte("end_time", end_date.isoformat())
        
        offset = (page - 1) * page_size
        result = query.order("start_time", desc=True).range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_plan(self, data: TrainingPlanCreate, creator_id: str) -> dict:
        plan_data = data.model_dump(exclude={"participant_ids", "material_ids"})
        plan_data["creator_id"] = creator_id
        plan_data["status"] = "draft"
        plan_data["start_time"] = data.start_time.isoformat()
        plan_data["end_time"] = data.end_time.isoformat()
        
        result = self.db.table("training_plans").insert(plan_data).execute()
        return result.data[0] if result.data else {}

    async def get_plan(self, plan_id: str) -> dict:
        result = self.db.table("training_plans").select("*").eq("id", plan_id).single().execute()
        if not result.data:
            raise NotFoundError("Training plan", plan_id)
        return result.data

    async def update_plan(self, plan_id: str, data: TrainingPlanUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        if "start_time" in update_data and update_data["start_time"]:
            update_data["start_time"] = update_data["start_time"].isoformat()
        if "end_time" in update_data and update_data["end_time"]:
            update_data["end_time"] = update_data["end_time"].isoformat()
        
        result = self.db.table("training_plans").update(update_data).eq("id", plan_id).execute()
        if not result.data:
            raise NotFoundError("Training plan", plan_id)
        return result.data[0]

    async def delete_plan(self, plan_id: str) -> bool:
        self.db.table("training_plans").delete().eq("id", plan_id).execute()
        return True

    async def create_record(self, plan_id: str, data: TrainingRecordCreate) -> dict:
        record_data = {"plan_id": plan_id, "summary": data.summary, "effectiveness": data.effectiveness}
        result = self.db.table("training_records").insert(record_data).execute()
        return result.data[0] if result.data else {}

    async def get_statistics(self, start_date: Optional[date] = None, end_date: Optional[date] = None) -> dict:
        query = self.db.table("training_plans").select("status")
        if start_date:
            query = query.gte("start_time", start_date.isoformat())
        if end_date:
            query = query.lte("end_time", end_date.isoformat())
        
        result = query.execute()
        data = result.data or []
        
        by_status = {}
        for item in data:
            status = item.get("status", "unknown")
            by_status[status] = by_status.get(status, 0) + 1
        
        return {"total": len(data), "by_status": by_status}

    async def list_materials(
        self, page: int = 1, page_size: int = 20,
        category: Optional[str] = None, keyword: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("training_materials").select("*", count="exact")
        if category:
            query = query.eq("category", category)
        if keyword:
            query = query.ilike("name", f"%{keyword}%")
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        return result.data or [], result.count or 0

    async def upload_material(self, file: UploadFile, category: str, tags: Optional[str], user_id: str) -> dict:
        return {"name": file.filename, "category": category, "uploaded": True}
