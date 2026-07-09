from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Float
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class RuleType(str, PyEnum):
    WORKFLOW = "workflow"
    DOCUMENT_REQUIREMENT = "document_requirement"
    AUDIT_AREA = "audit_area"
    DUE_DATE = "due_date"
    THRESHOLD = "threshold"
    STATUS = "status"
    RISK_CONTROL = "risk_control"

class Rule(Base):
    __tablename__ = "rules"
    
    id = Column(Integer, primary_key=True, index=True)
    rule_id = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(255), nullable=False)
    rule_type = Column(Enum(RuleType), nullable=False)
    condition = Column(Text, nullable=False)  # JSON format
    action = Column(Text, nullable=False)  # JSON format
    financial_year = Column(String(10), nullable=True)
    assessment_year = Column(String(10), nullable=True)
    industry = Column(String(100), nullable=True)
    engagement_type = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)
    version = Column(Integer, default=1)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Rule {self.rule_id}>"