from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Float, Date
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class BillingStatus(str, PyEnum):
    DRAFT = "draft"
    INVOICED = "invoiced"
    PARTIALLY_PAID = "partially_paid"
    FULLY_PAID = "fully_paid"
    OVERDUE = "overdue"
    CANCELLED = "cancelled"

class Billing(Base):
    __tablename__ = "billing"
    
    id = Column(Integer, primary_key=True, index=True)
    billing_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
    fee_amount = Column(Float, nullable=False)
    out_of_pocket = Column(Float, default=0)
    total_amount = Column(Float, nullable=False)
    invoice_date = Column(Date, nullable=True)
    due_date = Column(Date, nullable=True)
    paid_date = Column(Date, nullable=True)
    paid_amount = Column(Float, default=0)
    status = Column(Enum(BillingStatus), default=BillingStatus.DRAFT)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Billing {self.billing_id}>"