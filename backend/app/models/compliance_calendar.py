from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Date
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class ComplianceType(str, PyEnum):
    GST_RETURN = "gst_return"
    TDS_PAYMENT = "tds_payment"
    ROC_FILING = "roc_filing"
    INCOME_TAX = "income_tax"
    AUDIT = "audit"
    PAYROLL = "payroll"
    STATUTORY = "statutory"

class ComplianceStatus(str, PyEnum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    OVERDUE = "overdue"
    EXTENSION = "extension"

class ComplianceCalendar(Base):
    __tablename__ = "compliance_calendar"
    
    id = Column(Integer, primary_key=True, index=True)
    calendar_id = Column(String(50), unique=True, index=True, nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
    compliance_type = Column(Enum(ComplianceType), nullable=False)
    description = Column(String(255), nullable=True)
    due_date = Column(Date, nullable=False, index=True)
    reminder_date = Column(Date, nullable=True)
    status = Column(Enum(ComplianceStatus), default=ComplianceStatus.NOT_STARTED)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    notes = Column(Text, nullable=True)
    financial_year = Column(String(10), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<ComplianceCalendar {self.calendar_id}>"