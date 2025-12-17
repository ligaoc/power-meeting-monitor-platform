"""
违规事件Schema
"""
from typing import Optional
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class ViolationBase(BaseModel):
    camera_id: UUID
    meeting_room_id: UUID
    reservation_id: Optional[UUID] = None
    violation_type: str = Field(..., pattern="^(phone_usage|sleeping|entry|exit|other)$")
    image_url: str


class ViolationCreate(ViolationBase):
    pass


class ViolationProcess(BaseModel):
    status: str = Field(..., pattern="^(processed|dismissed)$")
    notes: Optional[str] = None


class ViolationResponse(ViolationBase):
    id: UUID
    captured_at: datetime
    status: str
    notes: Optional[str] = None
    processed_by: Optional[UUID] = None
    processed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
