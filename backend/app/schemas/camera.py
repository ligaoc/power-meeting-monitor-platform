"""
摄像头Schema
"""
from typing import Optional
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field, field_validator
import re


class CameraBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    code: str = Field(..., min_length=1, max_length=50)
    meeting_room_id: Optional[UUID] = None
    position_desc: Optional[str] = None
    model: Optional[str] = None
    ip_address: Optional[str] = None
    stream_url: str = Field(..., min_length=1)
    resolution: Optional[str] = None
    frame_rate: Optional[int] = Field(None, ge=1, le=60)

    @field_validator('stream_url')
    @classmethod
    def validate_stream_url(cls, v):
        if not re.match(r'^(rtsp|rtmp|http|https)://', v):
            raise ValueError('stream_url must start with rtsp://, rtmp://, http://, or https://')
        return v


class CameraCreate(CameraBase):
    pass


class CameraUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    position_desc: Optional[str] = None
    stream_url: Optional[str] = None
    resolution: Optional[str] = None
    frame_rate: Optional[int] = Field(None, ge=1, le=60)
    status: Optional[str] = None


class CameraResponse(CameraBase):
    id: UUID
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
