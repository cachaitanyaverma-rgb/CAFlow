from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Date
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class RequirementStatus(str, PyEnum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    RECEIVED = "received"
    REVIEWED = "reviewed"
    APPROVED = "approved"
    REJECTED = "rejected"
    PENDING_CLARIFICATION = "pending_clarification"

class RequirementPriority(str, PyEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Requirement(Base):
    __tablename__ = "requirements"
    
    id = Column(Integer, primary_key=True, index=True)
    requirement_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    area = Column(String(200), nullable=False)
    document_required = Column(String(255), nullable=False)
    client_friendly_description = Column(Text, nullable=True)
    priority = Column(Enum(RequirementPriority), default=RequirementPriority.MEDIUM)
    status = Column(Enum(RequirementStatus), default=RequirementStatus.NOT_STARTED)
    responsible_person = Column(Integer, ForeignKey("users.id"), nullable=True)
    expected_date = Column(Date, nullable=True)
    management_remarks = Column(Text, nullable=True)
    internal_remarks = Column(Text, nullable=True)
    mapped_document_id = Column(Integer, ForeignKey("documents.id"), nullable=True)
    sr_no = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Requirement {self.requirement_id}>"