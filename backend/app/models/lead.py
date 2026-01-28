from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base

class LeadSource(str, enum.Enum):
    WEBSITE = "website"
    EMAIL = "email"
    ADS = "ads"
    REFERRAL = "referral"
    OTHER = "other"

class LeadStatus(str, enum.Enum):
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    CONVERTED = "converted"
    LOST = "lost"

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    email = Column(String, nullable=False, index=True)
    phone = Column(String)
    company = Column(String)
    source = Column(Enum(LeadSource), default=LeadSource.WEBSITE, nullable=False)
    status = Column(Enum(LeadStatus), default=LeadStatus.NEW, nullable=False)
    ai_score = Column(Float, default=0.0)  # AI lead scoring (0-100)
    notes = Column(Text)
    expected_value = Column(Float, default=0.0)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=True)  # If converted
    assigned_to_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    assigned_to_user = relationship("User", back_populates="leads")
    customer = relationship("Customer", back_populates="leads")
