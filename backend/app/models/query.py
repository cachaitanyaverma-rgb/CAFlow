from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class QueryStatus(str, PyEnum):
    RAISED = "raised"
    ACKNOWLEDGED = "acknowledged"
    IN_PROGRESS = "in_progress"
    RESPONDED = "responded"
    UNDER_REVIEW = "under_review"
    CLARIFICATION_NEEDED = "clarification_needed"
    RESOLVED = "resolved"
    CLOSED = "closed"

class QueryPriority(str, PyEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class Query(Base):
    __tablename__ = "queries"
    
    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(String(50), unique=True, index=True, nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False, index=True)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    area = Column(String(200), nullable=False)
    query_text = Column(Text, nullable=False)
    raised_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    raised_to = Column(Integer, nullable=True)  # Client contact
    priority = Column(Enum(QueryPriority), default=QueryPriority.MEDIUM)
    status = Column(Enum(QueryStatus), default=QueryStatus.RAISED, index=True)
    client_response = Column(Text, nullable=True)
    response_date = Column(DateTime, nullable=True)
    closure_remarks = Column(Text, nullable=True)
    closed_date = Column(DateTime, nullable=True)
    linked_document_id = Column(Integer, ForeignKey("documents.id"), nullable=True)
    linked_evidence_id = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Query {self.query_id}>"