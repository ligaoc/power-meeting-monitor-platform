"""
会议室模型定义
Supabase表: meeting_rooms, reservations
"""
from typing import Optional, List, Any
from datetime import datetime
from uuid import UUID


class MeetingRoom:
    """会议室模型"""
    id: UUID
    name: str
    code: str
    department_id: Optional[UUID]
    location: str
    floor: Optional[str]
    capacity: int
    is_active: bool
    ai_rules: Optional[dict]
    created_at: datetime


class Reservation:
    """预定模型"""
    id: UUID
    meeting_room_id: UUID
    creator_id: UUID
    title: str
    description: Optional[str]
    start_time: datetime
    end_time: datetime
    status: str  # confirmed, cancelled, completed
    created_at: datetime
