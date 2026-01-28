from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base

class CustomerStatus(str, enum.Enum):
    LEAD = "lead"
    ACTIVE = "active"
    INACTIVE = "inactive"

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    email = Column(String, nullable=False, index=True)
    phone = Column(String)
    company = Column(String)
    status = Column(Enum(CustomerStatus), default=CustomerStatus.LEAD, nullable=False)
    notes = Column(Text)
    churn_risk_score = Column(Integer, default=0)  # 0-100, higher = more risk
    assigned_to_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    assigned_to_user = relationship("User", back_populates="customers")
    leads = relationship("Lead", back_populates="customer")
    pipeline_deals = relationship("PipelineDeal", back_populates="customer")
    tasks = relationship("Task", back_populates="customer")
