from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base

class PipelineStage(str, enum.Enum):
    NEW_LEAD = "new_lead"
    CONTACTED = "contacted"
    PROPOSAL = "proposal"
    NEGOTIATION = "negotiation"
    CLOSED = "closed"

class PipelineDeal(Base):
    __tablename__ = "pipeline_deals"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    stage = Column(Enum(PipelineStage), default=PipelineStage.NEW_LEAD, nullable=False)
    expected_revenue = Column(Float, default=0.0)
    probability = Column(Integer, default=0)  # 0-100%
    notes = Column(Text)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    assigned_to_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    closed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    customer = relationship("Customer", back_populates="pipeline_deals")
    assigned_to_user = relationship("User", back_populates="pipeline_deals")
