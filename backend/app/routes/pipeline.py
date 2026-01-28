from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.user import User
from app.models.pipeline import PipelineDeal, PipelineStage
from app.schemas.pipeline import PipelineDealCreate, PipelineDealUpdate, PipelineDealResponse
from app.utils import get_current_active_user

router = APIRouter()

@router.get("/", response_model=List[PipelineDealResponse])
def get_pipeline_deals(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    deals = db.query(PipelineDeal).offset(skip).limit(limit).all()
    return deals

@router.get("/by-stage/{stage}", response_model=List[PipelineDealResponse])
def get_deals_by_stage(
    stage: PipelineStage,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    deals = db.query(PipelineDeal).filter(PipelineDeal.stage == stage).all()
    return deals

@router.post("/", response_model=PipelineDealResponse)
def create_pipeline_deal(
    deal: PipelineDealCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    db_deal = PipelineDeal(**deal.dict())
    db.add(db_deal)
    db.commit()
    db.refresh(db_deal)
    return db_deal

@router.get("/{deal_id}", response_model=PipelineDealResponse)
def get_pipeline_deal(
    deal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    deal = db.query(PipelineDeal).filter(PipelineDeal.id == deal_id).first()
    if not deal:
        raise HTTPException(status_code=404, detail="Pipeline deal not found")
    return deal

@router.put("/{deal_id}", response_model=PipelineDealResponse)
def update_pipeline_deal(
    deal_id: int,
    deal_update: PipelineDealUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    deal = db.query(PipelineDeal).filter(PipelineDeal.id == deal_id).first()
    if not deal:
        raise HTTPException(status_code=404, detail="Pipeline deal not found")
    
    update_data = deal_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(deal, field, value)
    
    # If moved to closed, set closed_at
    if deal_update.stage == PipelineStage.CLOSED and not deal.closed_at:
        from datetime import datetime
        deal.closed_at = datetime.utcnow()
    
    db.commit()
    db.refresh(deal)
    return deal

@router.delete("/{deal_id}")
def delete_pipeline_deal(
    deal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    deal = db.query(PipelineDeal).filter(PipelineDeal.id == deal_id).first()
    if not deal:
        raise HTTPException(status_code=404, detail="Pipeline deal not found")
    
    db.delete(deal)
    db.commit()
    return {"message": "Pipeline deal deleted successfully"}
