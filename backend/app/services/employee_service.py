"""
员工服务
"""
from typing import Optional, List, Tuple
from fastapi import UploadFile
from supabase import Client

from app.core.exceptions import NotFoundError
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


class EmployeeService:
    def __init__(self, db: Client):
        self.db = db

    async def list_employees(
        self, page: int = 1, page_size: int = 20,
        department_id: Optional[str] = None, keyword: Optional[str] = None,
        position: Optional[str] = None
    ) -> Tuple[List[dict], int]:
        query = self.db.table("employees").select("*", count="exact")
        
        if department_id:
            query = query.eq("department_id", department_id)
        if keyword:
            query = query.or_(f"name.ilike.%{keyword}%,employee_no.ilike.%{keyword}%")
        if position:
            query = query.eq("position", position)
        
        offset = (page - 1) * page_size
        result = query.range(offset, offset + page_size - 1).execute()
        
        return result.data or [], result.count or 0

    async def create_employee(self, data: EmployeeCreate) -> dict:
        emp_data = data.model_dump()
        if data.birth_date:
            emp_data["birth_date"] = data.birth_date.isoformat()
        if data.hire_date:
            emp_data["hire_date"] = data.hire_date.isoformat()
        
        result = self.db.table("employees").insert(emp_data).execute()
        return result.data[0] if result.data else {}

    async def get_employee(self, employee_id: str) -> dict:
        result = self.db.table("employees").select("*").eq("id", employee_id).single().execute()
        if not result.data:
            raise NotFoundError("Employee", employee_id)
        return result.data

    async def update_employee(self, employee_id: str, data: EmployeeUpdate) -> dict:
        update_data = data.model_dump(exclude_unset=True)
        result = self.db.table("employees").update(update_data).eq("id", employee_id).execute()
        if not result.data:
            raise NotFoundError("Employee", employee_id)
        return result.data[0]

    async def delete_employee(self, employee_id: str) -> bool:
        self.db.table("employees").delete().eq("id", employee_id).execute()
        return True

    async def get_directory(self) -> List[dict]:
        """获取组织通讯录树形结构"""
        depts = self.db.table("departments").select("*").execute()
        emps = self.db.table("employees").select("id, name, department_id, position, phone").execute()
        
        dept_map = {d["id"]: {**d, "children": [], "employees": []} for d in (depts.data or [])}
        
        for emp in (emps.data or []):
            dept_id = emp.get("department_id")
            if dept_id and dept_id in dept_map:
                dept_map[dept_id]["employees"].append(emp)
        
        # 构建树
        roots = []
        for dept in dept_map.values():
            parent_id = dept.get("parent_id")
            if parent_id and parent_id in dept_map:
                dept_map[parent_id]["children"].append(dept)
            else:
                roots.append(dept)
        
        return roots

    async def import_employees(self, file: UploadFile) -> dict:
        return {"imported": 0, "errors": []}

    async def export_employees(self, employee_ids: Optional[List[str]], department_id: Optional[str]) -> dict:
        return {"download_url": "/files/employees_export.xlsx"}
