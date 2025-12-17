"""
培训Schema
"""
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class TrainingPlanBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    category_id: Optional[UUID] = None
    start_time: datetime
    end_time: datetime
    location: Optional[str] = None
    content: Optional[str] = None
    objectives: Optional[str] = None
    trainer_type: Optional[str] = None
    trainer_name: Optional[str] = None


class TrainingPlanCreate(TrainingPlanBase):
    participant_ids: Optional[List[UUID]] = None
    material_ids: Optional[List[UUID]] = None


class TrainingPlanUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    location: Optional[str] = None
    content: Optional[str] = None
    status: Optional[str] = None


class TrainingPlanResponse(TrainingPlanBase):
    id: UUID
    status: str
    created_at: datetime
    creator_id: UUID

    class Config:
        from_attributes = True


class TrainingRecordCreate(BaseModel):
    attendance_ids: List[UUID]
    summary: Optional[str] = None
    effectiveness: Optional[int] = Field(None, ge=1, le=5)
