from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class EvidenceStatus(str, PyEnum):
    PENDING = "pending"
    UPLOADED = "uploaded"
    REVIEWED = "reviewed"
    APPROVED = "approved"
    REJECTED = "rejected"

class Evidence(Base):
    __tablename__ = "evidence"
    
    id = Column(Integer, primary_key=True, index=True)
    evidence_id = Column(String(50), unique=True, index=True, nullable=False)
    control_id = Column(Integer, ForeignKey("controls.id"), nullable=False, index=True)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=False)
    evidence_type = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    status = Column(Enum(EvidenceStatus), default=EvidenceStatus.PENDING)
    extracted_points = Column(Text, nullable=True)  # JSON or text
    ai_assessment = Column(Text, nullable=True)
    reviewer_assessment = Column(Text, nullable=True)
    confidence_score = Column(Integer, nullable=True)  # 0-100
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    reviewed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Evidence {self.evidence_id}>"