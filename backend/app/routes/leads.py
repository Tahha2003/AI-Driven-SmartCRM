from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.user import User
from app.models.lead import Lead, LeadStatus
from app.schemas.lead import LeadCreate, LeadUpdate, LeadResponse
from app.utils import get_current_active_user
from app.services.ai_service import AIService

router = APIRouter()
ai_service = AIService()

@router.get("/", response_model=List[LeadResponse])
def get_leads(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    leads = db.query(Lead).offset(skip).limit(limit).all()
    return leads

@router.post("/", response_model=LeadResponse)
def create_lead(
    lead: LeadCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_lead = Lead(**lead.dict())
    
    # Calculate AI lead score
    db_lead.ai_score = ai_service.calculate_lead_score(db_lead)
    
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead

@router.get("/{lead_id}", response_model=LeadResponse)
def get_lead(
    lead_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.put("/{lead_id}", response_model=LeadResponse)
def update_lead(
    lead_id: int,
    lead_update: LeadUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    update_data = lead_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(lead, field, value)
    
    # Recalculate AI score if relevant fields changed
    if any(field in update_data for field in ['source', 'expected_value', 'company']):
        lead.ai_score = ai_service.calculate_lead_score(lead)
    
    db.commit()
    db.refresh(lead)
    return lead

@router.post("/{lead_id}/convert", response_model=LeadResponse)
def convert_lead_to_customer(
    lead_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    # Create customer from lead
    from app.models.customer import Customer, CustomerStatus
    customer = Customer(
        name=lead.name,
        email=lead.email,
        phone=lead.phone,
        company=lead.company,
        status=CustomerStatus.ACTIVE,
        assigned_to_id=lead.assigned_to_id
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    
    # Update lead
    lead.status = LeadStatus.CONVERTED
    lead.customer_id = customer.id
    db.commit()
    db.refresh(lead)
    
    return lead

@router.delete("/{lead_id}")
def delete_lead(
    lead_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    lead = db.query(Lead).filter(Lead.id == lead_id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    db.delete(lead)
    db.commit()
    return {"message": "Lead deleted successfully"}
