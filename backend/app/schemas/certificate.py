"""
证书Schema
"""
from typing import Optional
from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel, Field


class CertificateBase(BaseModel):
    employee_id: UUID
    category_id: Optional[UUID] = None
    name: str = Field(..., min_length=1, max_length=200)
    cert_number: str = Field(..., min_length=1, max_length=100)
    issuing_authority: Optional[str] = None
    issue_date: date
    expiry_date: Optional[date] = None


class CertificateCreate(CertificateBase):
    pass


class CertificateUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    cert_number: Optional[str] = None
    issuing_authority: Optional[str] = None
    issue_date: Optional[date] = None
    expiry_date: Optional[date] = None
    status: Optional[str] = None


class CertificateResponse(CertificateBase):
    id: UUID
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
