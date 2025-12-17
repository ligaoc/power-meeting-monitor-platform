"""
证书服务
"""
from typing import Optional, List, Tuple
from datetime import date, timedelta
from supabase import Client

from app.core.exceptions import NotFoundError
from app.schemas.certificate import CertificateCreate, CertificateUpdate


class CertificateService:
    def __init__(self, db: Client):
        self.db = db

    async def list_certificates(
        self, page: int = 1, page_size: int = 20,
        employee_id: Optional[str] = None, category_id: Optional[str] = None,
        status: Optional[str] = None, expiring_days: Optional[int] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("certificates").select("*", count="exact")
        
        if employee_id:
            query = query.eq("employee_id", employee_id)
        if category_id:
            query = query.eq("category_id", category_id)
        if status:
            query = query.eq("status", status)
        if expiring_days:
            expiry_date = (date.today() + timedelta(days=expiring_days)).isoformat()
            query = query.lte("expiry_date", expiry_date).gte("expiry_date", date.today().isoformat())
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_certificate(self, data: CertificateCreate) -> dict:
        cert_data = data.model_dump()
        cert_data["status"] = "valid"
        cert_data["issue_date"] = data.issue_date.isoformat()
        if data.expiry_date:
            cert_data["expiry_date"] = data.expiry_date.isoformat()
        
        result = self.db.table("certificates").insert(cert_data).execute()
        return result.data[0] if result.data else {}

    async def get_certificate(self, certificate_id: str) -> dict:
        result = self.db.table("certificates").select("*").eq("id", certificate_id).single().execute()
        if not result.data:
            raise NotFoundError("Certificate", certificate_id)
        return result.data

    async def update_certificate(self, certificate_id: str, data: CertificateUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        if "issue_date" in update_data and update_data["issue_date"]:
            update_data["issue_date"] = update_data["issue_date"].isoformat()
        if "expiry_date" in update_data and update_data["expiry_date"]:
            update_data["expiry_date"] = update_data["expiry_date"].isoformat()
        
        result = self.db.table("certificates").update(update_data).eq("id", certificate_id).execute()
        if not result.data:
            raise NotFoundError("Certificate", certificate_id)
        return result.data[0]

    async def delete_certificate(self, certificate_id: str) -> bool:
        self.db.table("certificates").delete().eq("id", certificate_id).execute()
        return True

    async def get_expiring_certificates(self, days: int = 30) -> List[dict]:
        """获取即将到期的证书"""
        expiry_date = (date.today() + timedelta(days=days)).isoformat()
        result = self.db.table("certificates").select("*").lte("expiry_date", expiry_date).gte("expiry_date", date.today().isoformat()).eq("status", "valid").execute()
        return result.data or []

    async def export_certificates(self, certificate_ids: Optional[List[str]], format: str) -> dict:
        return {"download_url": f"/files/certificates_export.{format}", "format": format}
