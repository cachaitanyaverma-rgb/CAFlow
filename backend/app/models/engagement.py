from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Date, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
from enum import Enum as PyEnum

class EngagementType(str, PyEnum):
    STATUTORY_AUDIT = "statutory_audit"
    LIMITED_REVIEW = "limited_review"
    TAX_AUDIT = "tax_audit"
    INTERNAL_AUDIT = "internal_audit"
    IFC = "ifc"
    IFCFR = "ifcfr"
    GST_COMPLIANCE = "gst_compliance"
    GST_REVIEW = "gst_review"
    TDS_COMPLIANCE = "tds_compliance"
    INCOME_TAX_RETURN = "income_tax_return"
    ROC_FILING = "roc_filing"
    PAYROLL_COMPLIANCE = "payroll_compliance"
    ACCOUNTING = "accounting"
    MIS = "mis"
    NOTICE = "notice"
    DUE_DILIGENCE = "due_diligence"
    CERTIFICATION = "certification"

class EngagementStatus(str, PyEnum):
    DRAFT = "draft"
    PLANNING = "planning"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"
    CANCELLED = "cancelled"

class Engagement(Base):
    __tablename__ = "engagements"
    
    id = Column(Integer, primary_key=True, index=True)
    engagement_id = Column(String(50), unique=True, index=True, nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
    engagement_type = Column(Enum(EngagementType), nullable=False)
    financial_year = Column(String(10), nullable=True)  # 2024-25
    assessment_year = Column(String(10), nullable=True)  # AY 2024-25
    period_from = Column(Date, nullable=True)
    period_to = Column(Date, nullable=True)
    scope = Column(Text, nullable=True)
    due_date = Column(Date, nullable=True, index=True)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    partner_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    status = Column(Enum(EngagementStatus), default=EngagementStatus.DRAFT)
    priority = Column(String(20), default="medium")  # low, medium, high, critical
    fee_amount = Column(Integer, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    client = relationship("Client")
    
    def __repr__(self):
        return f"<Engagement {self.engagement_id}>"