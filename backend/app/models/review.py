from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum, Boolean
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class ReviewStatus(str, PyEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    NEEDS_REVISION = "needs_revision"
    ESCALATED = "escalated"

class ReviewType(str, PyEnum):
    DOCUMENT_REVIEW = "document_review"
    WORKING_PAPER_REVIEW = "working_paper_review"
    QUERY_REVIEW = "query_review"
    AUDIT_REVIEW = "audit_review"
    FINAL_REVIEW = "final_review"
    PARTNER_REVIEW = "partner_review"

class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    review_id = Column(String(50), unique=True, index=True, nullable=False)
    engagement_id = Column(Integer, ForeignKey("engagements.id"), nullable=False, index=True)
    review_type = Column(Enum(ReviewType), nullable=False)
    reviewed_item_type = Column(String(100), nullable=False)  # document, wp, query, etc.
    reviewed_item_id = Column(String(50), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum(ReviewStatus), default=ReviewStatus.PENDING, index=True)
    comments = Column(Text, nullable=True)
    risk_level = Column(String(20), nullable=True)  # low, medium, high
    ai_confidence = Column(Integer, nullable=True)  # 0-100
    override_reason = Column(Text, nullable=True)
    requested_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime, nullable=True)
    
    def __repr__(self):
        return f"<Review {self.review_id}>"