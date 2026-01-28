from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from app.models.customer import CustomerStatus

class CustomerBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None
    status: CustomerStatus
    notes: Optional[str] = None

class CustomerCreate(CustomerBase):
    assigned_to_id: Optional[int] = None

class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    company: Optional[str] = None
    status: Optional[CustomerStatus] = None
    notes: Optional[str] = None
    assigned_to_id: Optional[int] = None

class CustomerResponse(CustomerBase):
    id: int
    churn_risk_score: int
    assigned_to_id: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
