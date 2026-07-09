from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Date
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class NoticeType(str, PyEnum):
    INCOME_TAX = "income_tax"
    GST = "gst"
    TDS = "tds"
    MCA = "mca"
    ROC = "roc"
    OTHER = "other"

class NoticeStatus(str, PyEnum):
    RECEIVED = "received"
    UNDER_REVIEW = "under_review"
    REPLY_DRAFTED = "reply_drafted"
    REPLY_SUBMITTED = "reply_submitted"
    HEARING_SCHEDULED = "hearing_scheduled"
    HEARING_COMPLETED = "hearing_completed"
    ORDER_RECEIVED = "order_received"
    APPEAL_FILED = "appeal_filed"
    CLOSED = "closed"

class Notice(Base):
    __tablename__ = "notices"
    
    id = Column(Integer, primary_key=True, index=True)
    notice_id = Column(String(50), unique=True, index=True, nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
    notice_type = Column(Enum(NoticeType), nullable=False)
    notice_date = Column(Date, nullable=True)
    issue_description = Column(Text, nullable=False)
    status = Column(Enum(NoticeStatus), default=NoticeStatus.RECEIVED)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    reply_deadline = Column(Date, nullable=True)
    hearing_date = Column(Date, nullable=True)
    hearing_location = Column(String(255), nullable=True)
    outcome = Column(Text, nullable=True)
    demand_amount = Column(Float, nullable=True)
    refund_amount = Column(Float, nullable=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Notice {self.notice_id}>"