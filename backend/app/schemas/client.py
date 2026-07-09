from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class EntityType(str, Enum):
    SOLE_PROPRIETOR = "sole_proprietor"
    PARTNERSHIP = "partnership"
    LLP = "llp"
    PVT_LIMITED = "pvt_limited"
    PUBLIC_LIMITED = "public_limited"

class ClientCreate(BaseModel):
    name: str = Field(..., min_length=1)
    entity_type: EntityType
    pan: Optional[str] = None
    gstin: Optional[str] = None
    cin: Optional[str] = None
    tan: Optional[str] = None
    industry: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    contact_person: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    gst_applicable: bool = False
    tds_applicable: bool = False
    audit_applicable: bool = False

class ClientUpdate(BaseModel):
    name: Optional[str] = None
    contact_person: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    industry: Optional[str] = None
    status: Optional[str] = None

class ClientResponse(BaseModel):
    id: int
    name: str
    entity_type: str
    pan: Optional[str]
    gstin: Optional[str]
    cin: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    status: str
    gst_applicable: bool
    tds_applicable: bool
    audit_applicable: bool
    created_at: datetime
    
    class Config:
        from_attributes = True