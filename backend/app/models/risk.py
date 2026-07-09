from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Float
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class RiskLevel(str, PyEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Risk(Base):
    __tablename__ = "risks"
    
    id = Column(Integer, primary_key=True, index=True)
    risk_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    risk_event = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    likelihood = Column(String(20), nullable=True)  # low, medium, high
    impact = Column(String(20), nullable=True)
    inherent_risk_level = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM)
    mapped_control_id = Column(Integer, ForeignKey("controls.id"), nullable=True)
    control_effectiveness = Column(String(20), nullable=True)
    residual_risk_level = Column(Enum(RiskLevel), default=RiskLevel.MEDIUM)
    mitigation_plan = Column(Text, nullable=True)
    owner = Column(String(255), nullable=True)
    status = Column(String(50), default="active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Risk {self.risk_id}>"