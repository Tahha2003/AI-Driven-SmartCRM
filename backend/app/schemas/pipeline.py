from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.pipeline import PipelineStage

class PipelineDealBase(BaseModel):
    title: str
    stage: PipelineStage
    expected_revenue: float = 0.0
    probability: int = 0
    notes: Optional[str] = None

class PipelineDealCreate(PipelineDealBase):
    customer_id: int
    assigned_to_id: int

class PipelineDealUpdate(BaseModel):
    title: Optional[str] = None
    stage: Optional[PipelineStage] = None
    expected_revenue: Optional[float] = None
    probability: Optional[int] = None
    notes: Optional[str] = None
    assigned_to_id: Optional[int] = None

class PipelineDealResponse(PipelineDealBase):
    id: int
    customer_id: int
    assigned_to_id: int
    closed_at: Optional[datetime]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
