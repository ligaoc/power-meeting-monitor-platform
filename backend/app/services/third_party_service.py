"""
第三方服务
"""
from typing import Optional, List, Tuple
from fastapi import UploadFile
from supabase import Client

from app.core.exceptions import NotFoundError
from app.schemas.third_party import CompanyCreate, CompanyUpdate, PersonnelCreate, PersonnelUpdate


class ThirdPartyService:
    def __init__(self, db: Client):
        self.db = db

    async def list_companies(
        self, page: int = 1, page_size: int = 20,
        keyword: Optional[str] = None, company_type: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("third_party_companies").select("*", count="exact")
        
        if keyword:
            query = query.ilike("name", f"%{keyword}%")
        if company_type:
            query = query.eq("company_type", company_type)
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_company(self, data: CompanyCreate) -> dict:
        result = self.db.table("third_party_companies").insert(data.model_dump()).execute()
        return result.data[0] if result.data else {}

    async def get_company(self, company_id: str) -> dict:
        result = self.db.table("third_party_companies").select("*").eq("id", company_id).single().execute()
        if not result.data:
            raise NotFoundError("Company", company_id)
        return result.data

    async def update_company(self, company_id: str, data: CompanyUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        result = self.db.table("third_party_companies").update(update_data).eq("id", company_id).execute()
        if not result.data:
            raise NotFoundError("Company", company_id)
        return result.data[0]

    async def delete_company(self, company_id: str) -> bool:
        self.db.table("third_party_companies").delete().eq("id", company_id).execute()
        return True

    async def list_personnel(
        self, page: int = 1, page_size: int = 20,
        company_id: Optional[str] = None, position_id: Optional[str] = None,
        keyword: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("third_party_personnel").select("*", count="exact")
        
        if company_id:
            query = query.eq("company_id", company_id)
        if position_id:
            query = query.eq("position_id", position_id)
        if keyword:
            query = query.ilike("name", f"%{keyword}%")
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_personnel(self, data: PersonnelCreate) -> dict:
        result = self.db.table("third_party_personnel").insert(data.model_dump()).execute()
        return result.data[0] if result.data else {}

    async def update_personnel(self, personnel_id: str, data: PersonnelUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        result = self.db.table("third_party_personnel").update(update_data).eq("id", personnel_id).execute()
        if not result.data:
            raise NotFoundError("Personnel", personnel_id)
        return result.data[0]

    async def delete_personnel(self, personnel_id: str) -> bool:
        self.db.table("third_party_personnel").delete().eq("id", personnel_id).execute()
        return True

    async def import_data(self, file: UploadFile, type: str) -> dict:
        return {"imported": 0, "errors": []}
