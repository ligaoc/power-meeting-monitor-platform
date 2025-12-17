"""
系统服务
"""
from typing import List
from supabase import Client


class SystemService:
    def __init__(self, db: Client):
        self.db = db

    async def get_department_tree(self) -> List[dict]:
        """获取部门树"""
        result = self.db.table("departments").select("*").execute()
        depts = result.data or []
        
        dept_map = {d["id"]: {**d, "children": []} for d in depts}
        roots = []
        
        for dept in dept_map.values():
            parent_id = dept.get("parent_id")
            if parent_id and parent_id in dept_map:
                dept_map[parent_id]["children"].append(dept)
            else:
                roots.append(dept)
        
        return roots

    async def create_department(self, data: dict) -> dict:
        result = self.db.table("departments").insert(data).execute()
        return result.data[0] if result.data else {}
