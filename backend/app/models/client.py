from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Enum
from sqlalchemy.sql import func
from app.core.database import Base
from enum import Enum as PyEnum

class EntityType(str, PyEnum):
    SOLE_PROPRIETOR = "sole_proprietor"
    PARTNERSHIP = "partnership"
    LLP = "llp"
    PVT_LIMITED = "pvt_limited"
    PUBLIC_LIMITED = "public_limited"
    HUF = "huf"
    AOP = "aop"
    TRUST = "trust"

class Client(Base):
    __tablename__ = "clients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    entity_type = Column(Enum(EntityType), nullable=False)
    pan = Column(String(10), unique=True, index=True, nullable=True)
    gstin = Column(String(15), unique=True, index=True, nullable=True)
    cin = Column(String(21), unique=True, index=True, nullable=True)
    tan = Column(String(10), unique=True, index=True, nullable=True)
    industry = Column(String(100), nullable=True)
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pincode = Column(String(10), nullable=True)
    contact_person = Column(String(255), nullable=True)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(20), nullable=True)
    accounting_framework = Column(String(50), nullable=True)  # IFRS, Ind-AS, etc.
    gst_applicable = Column(Boolean, default=False)
    tds_applicable = Column(Boolean, default=False)
    audit_applicable = Column(Boolean, default=False)
    status = Column(String(50), default="active", index=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<Client {self.name}>"