"""
会议室Schema
"""
from typing import Optional, List, Any
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class MeetingRoomBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    location: str = Field(..., min_length=1, max_length=200)
    floor: Optional[str] = None
    capacity: int = Field(..., ge=1, le=1000)
    department_id: Optional[UUID] = None
    ai_rules: Optional[dict] = None


class MeetingRoomCreate(MeetingRoomBase):
    pass


class MeetingRoomUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    location: Optional[str] = Field(None, min_length=1, max_length=200)
    floor: Optional[str] = None
    capacity: Optional[int] = Field(None, ge=1, le=1000)
    is_active: Optional[bool] = None
    ai_rules: Optional[dict] = None


class MeetingRoomResponse(MeetingRoomBase):
    id: UUID
    is_active: bool
    created_at: datetime
    cameras: List[Any] = []

    class Config:
        from_attributes = True
