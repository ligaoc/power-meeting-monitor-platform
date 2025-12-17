"""
员工Schema
"""
from typing import Optional
from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel, Field, EmailStr


class EmployeeBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    gender: Optional[str] = Field(None, pattern="^(male|female)$")
    birth_date: Optional[date] = None
    id_card: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    employee_no: str = Field(..., min_length=1, max_length=50)
    department_id: Optional[UUID] = None
    position: Optional[str] = None
    level: Optional[str] = None
    hire_date: Optional[date] = None
    education: Optional[str] = None
    degree: Optional[str] = None
    school: Optional[str] = None
    major: Optional[str] = None


class EmployeeCreate(EmployeeBase):
    user_id: Optional[UUID] = None
    photo_url: Optional[str] = None


class EmployeeUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    department_id: Optional[UUID] = None
    position: Optional[str] = None
    level: Optional[str] = None


class EmployeeResponse(EmployeeBase):
    id: UUID
    user_id: Optional[UUID] = None
    photo_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
