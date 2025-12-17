"""
违规事件模型定义
Supabase表: violations
"""
from typing import Optional
from datetime import datetime
from uuid import UUID


class Violation:
    """违规事件模型"""
    id: UUID
    camera_id: UUID
    meeting_room_id: UUID
    reservation_id: Optional[UUID]
    violation_type: str  # phone_usage, sleeping, entry, exit, other
    image_url: str
    captured_at: datetime
    status: str  # pending, processed, dismissed
    notes: Optional[str]
    processed_by: Optional[UUID]
    processed_at: Optional[datetime]
