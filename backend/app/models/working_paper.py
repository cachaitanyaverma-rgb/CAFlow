from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class WorkingPaperType(str, PyEnum):
    RECONCILIATION = "reconciliation"
    TESTING = "testing"
    ANALYSIS = "analysis"
    EVIDENCE = "evidence"
    CALCULATION = "calculation"
    PROCEDURE = "procedure"

class WorkingPaper(Base):
    __tablename__ = "working_papers"
    
    id = Column(Integer, primary_key=True, index=True)
    working_paper_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    audit_area_id = Column(Integer, ForeignKey("audit_areas.id"), nullable=True)
    wp_type = Column(Enum(WorkingPaperType), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    preparer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    status = Column(String(50), default="draft")  # draft, in_review, approved
    findings = Column(Text, nullable=True)
    recommendations = Column(Text, nullable=True)
    document_id = Column(Integer, ForeignKey("documents.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<WorkingPaper {self.working_paper_id}>"