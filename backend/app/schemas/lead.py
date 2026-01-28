from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from app.models.lead import LeadSource, LeadStatus

class LeadBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None
    source: LeadSource
    status: LeadStatus
    notes: Optional[str] = None
    expected_value: float = 0.0

class LeadCreate(LeadBase):
    assigned_to_id: Optional[int] = None

class LeadUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    source: Optional[LeadSource] = None
    status: Optional[LeadStatus] = None
    notes: Optional[str] = None
    expected_value: Optional[float] = None
    assigned_to_id: Optional[int] = None

class LeadResponse(LeadBase):
    id: int
    ai_score: float
    customer_id: Optional[int]
    assigned_to_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
