from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Float, Date
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class AuditAreaType(str, PyEnum):
    PPE = "ppe"
    CWIP = "cwip"
    REVENUE = "revenue"
    RECEIVABLES = "receivables"
    INVENTORY = "inventory"
    PURCHASES = "purchases"
    PAYABLES = "payables"
    PAYROLL = "payroll"
    BORROWINGS = "borrowings"
    CASH_BANK = "cash_bank"
    INVESTMENTS = "investments"
    TAXATION = "taxation"
    GST = "gst"
    TDS = "tds"
    RELATED_PARTIES = "related_parties"
    PROVISIONS = "provisions"
    CONTINGENT = "contingent"
    EQUITY = "equity"
    SUBSEQUENT = "subsequent"
    GOING_CONCERN = "going_concern"

class AuditArea(Base):
    __tablename__ = "audit_areas"
    
    id = Column(Integer, primary_key=True, index=True)
    audit_area_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    area_type = Column(Enum(AuditAreaType), nullable=False)
    description = Column(Text, nullable=True)
    materiality = Column(Float, nullable=True)
    inherent_risk = Column(String(20), nullable=True)  # low, medium, high
    control_risk = Column(String(20), nullable=True)
    detection_risk = Column(String(20), nullable=True)
    audit_risk = Column(String(20), nullable=True)
    lead_schedule = Column(String(255), nullable=True)
    status = Column(String(50), default="draft")
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<AuditArea {self.audit_area_id}>"