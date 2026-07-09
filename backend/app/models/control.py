from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean, Float
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class ControlType(str, PyEnum):
    PREVENTIVE = "preventive"
    DETECTIVE = "detective"
    CORRECTIVE = "corrective"

class ControlStatus(str, PyEnum):
    DESIGNED = "designed"
    OPERATING = "operating"
    INEFFECTIVE = "ineffective"
    NOT_TESTED = "not_tested"

class Control(Base):
    __tablename__ = "controls"
    
    id = Column(Integer, primary_key=True, index=True)
    control_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    control_type = Column(Enum(ControlType), nullable=False)
    description = Column(Text, nullable=False)
    objective = Column(Text, nullable=True)
    owner = Column(String(255), nullable=True)
    frequency = Column(String(50), nullable=True)  # daily, weekly, monthly
    evidence_required = Column(Text, nullable=True)
    status = Column(Enum(ControlStatus), default=ControlStatus.NOT_TESTED)
    design_effectiveness = Column(String(20), nullable=True)  # effective, ineffective
    operating_effectiveness = Column(String(20), nullable=True)
    testing_date = Column(DateTime, nullable=True)
    tester_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    findings = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Control {self.control_id}>"