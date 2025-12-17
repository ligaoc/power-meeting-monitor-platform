"""
第三方Schema
"""
from typing import Optional
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field


class CompanyBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    credit_code: Optional[str] = None
    company_type: Optional[str] = None
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    projects: Optional[str] = None


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    contact_person: Optional[str] = None
    contact_phone: Optional[str] = None
    projects: Optional[str] = None


class CompanyResponse(CompanyBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class PersonnelBase(BaseModel):
    company_id: UUID
    position_id: Optional[UUID] = None
    name: str = Field(..., min_length=1, max_length=50)
    gender: Optional[str] = Field(None, pattern="^(male|female)$")
    phone: Optional[str] = None
    id_card: Optional[str] = None


class PersonnelCreate(PersonnelBase):
    pass


class PersonnelUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    position_id: Optional[UUID] = None
    phone: Optional[str] = None


class PersonnelResponse(PersonnelBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
