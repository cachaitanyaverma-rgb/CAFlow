from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class TemplateCategory(str, PyEnum):
    REQUIREMENT_LIST = "requirement_list"
    SOP = "sop"
    RCM = "rcm"
    WORKING_PAPER = "working_paper"
    QUERY_TRACKER = "query_tracker"
    DOCUMENT_TRACKER = "document_tracker"
    REVIEW_NOTES = "review_notes"
    AUDIT_CHECKLIST = "audit_checklist"
    REPORT = "report"

class Template(Base):
    __tablename__ = "templates"
    
    id = Column(Integer, primary_key=True, index=True)
    template_id = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False, index=True)
    category = Column(Enum(TemplateCategory), nullable=False)
    content = Column(Text, nullable=False)
    industry = Column(String(100), nullable=True)
    engagement_type = Column(String(100), nullable=True)
    version = Column(Integer, default=1)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Template {self.template_id}>"