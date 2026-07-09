from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import date
from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.engagement import Engagement, EngagementType, EngagementStatus
from app.models.client import Client
import uuid

router = APIRouter()

class EngagementCreate(BaseModel):
    client_id: int
    engagement_type: EngagementType
    financial_year: Optional[str] = None
    period_from: Optional[date] = None
    period_to: Optional[date] = None
    scope: Optional[str] = None
    due_date: Optional[date] = None
    priority: str = "medium"
    fee_amount: Optional[int] = None

class EngagementResponse(BaseModel):
    id: int
    engagement_id: str
    client_id: int
    engagement_type: str
    status: str
    due_date: Optional[date]
    priority: str
    
    class Config:
        from_attributes = True

@router.post("/", response_model=EngagementResponse)
def create_engagement(eng_data: EngagementCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Create a new engagement"""
    client = db.query(Client).filter(Client.id == eng_data.client_id).first()
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Client not found"
        )
    
    new_engagement = Engagement(
        engagement_id=f"ENG-{uuid.uuid4().hex[:8].upper()}",
        client_id=eng_data.client_id,
        engagement_type=eng_data.engagement_type,
        financial_year=eng_data.financial_year,
        period_from=eng_data.period_from,
        period_to=eng_data.period_to,
        scope=eng_data.scope,
        due_date=eng_data.due_date,
        assigned_to=current_user.id,
        priority=eng_data.priority,
        fee_amount=eng_data.fee_amount
    )
    db.add(new_engagement)
    db.commit()
    db.refresh(new_engagement)
    return new_engagement

@router.get("/", response_model=list[EngagementResponse])
def list_engagements(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    client_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List engagements"""
    query = db.query(Engagement)
    if client_id:
        query = query.filter(Engagement.client_id == client_id)
    if status:
        query = query.filter(Engagement.status == status)
    
    engagements = query.offset(skip).limit(limit).all()
    return engagements

@router.get("/{engagement_id}", response_model=EngagementResponse)
def get_engagement(engagement_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Get engagement by ID"""
    engagement = db.query(Engagement).filter(Engagement.id == engagement_id).first()
    if not engagement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engagement not found"
        )
    return engagement

@router.put("/{engagement_id}", response_model=EngagementResponse)
def update_engagement(engagement_id: int, eng_update: dict, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Update engagement"""
    engagement = db.query(Engagement).filter(Engagement.id == engagement_id).first()
    if not engagement:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engagement not found"
        )
    
    for key, value in eng_update.items():
        if value is not None and hasattr(engagement, key):
            setattr(engagement, key, value)
    
    db.commit()
    db.refresh(engagement)
    return engagement