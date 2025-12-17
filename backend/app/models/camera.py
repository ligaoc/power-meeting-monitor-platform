"""
摄像头模型定义
Supabase表: cameras
"""
from typing import Optional
from datetime import datetime
from uuid import UUID


class Camera:
    """摄像头模型"""
    id: UUID
    name: str
    code: str
    meeting_room_id: Optional[UUID]
    position_desc: Optional[str]
    model: Optional[str]
    ip_address: Optional[str]
    stream_url: str
    resolution: Optional[str]
    frame_rate: Optional[int]
    status: str  # online, offline, error
    created_at: datetime
