from sqlalchemy.orm import Session
from app.models.client import Client
from app.models.engagement import Engagement, EngagementType
from app.models.requirement import Requirement, RequirementStatus, RequirementPriority
from app.agents.agents import LRAgent
import uuid

class RequirementService:
    """
    Service for managing requirements and LR generation
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.lr_agent = LRAgent()
    
    def generate_lr(self, engagement_id: int, client_id: int) -> list:
        """
        Generate requirement list for an engagement
        """
        # Get engagement details
        engagement = self.db.query(Engagement).filter(
            Engagement.id == engagement_id
        ).first()
        
        if not engagement:
            return []
        
        # Get client details
        client = self.db.query(Client).filter(Client.id == client_id).first()
        
        if not client:
            return []
        
        # Generate LR using agent
        applicable_laws = []
        if client.gst_applicable:
            applicable_laws.append("GST")
        if client.tds_applicable:
            applicable_laws.append("TDS")
        if client.audit_applicable:
            applicable_laws.append("Audit")
        
        lr_items = self.lr_agent.generate_lr(
            engagement_type=engagement.engagement_type.value,
            industry=client.industry or "General",
            entity_type=client.entity_type.value,
            applicable_laws=applicable_laws
        )
        
        # Save requirements to database
        requirements = []
        for idx, item in enumerate(lr_items, 1):
            requirement = Requirement(
                requirement_id=f"REQ-{uuid.uuid4().hex[:8].upper()}",
                engagement_id=engagement_id,
                area=item["area"],
                document_required=item["document_required"],
                client_friendly_description=item.get("client_friendly_description"),
                priority=RequirementPriority(item.get("priority", "medium")),
                status=RequirementStatus.NOT_STARTED,
                sr_no=idx
            )
            self.db.add(requirement)
            requirements.append(requirement)
        
        self.db.commit()
        return requirements
    
    def mark_received(self, requirement_id: int) -> Requirement:
        """
        Mark requirement as received
        """
        requirement = self.db.query(Requirement).filter(
            Requirement.id == requirement_id
        ).first()
        
        if requirement:
            requirement.status = RequirementStatus.RECEIVED
            self.db.commit()
        
        return requirement
    
    def link_document(self, requirement_id: int, document_id: int) -> Requirement:
        """
        Link document to requirement
        """
        requirement = self.db.query(Requirement).filter(
            Requirement.id == requirement_id
        ).first()
        
        if requirement:
            requirement.mapped_document_id = document_id
            requirement.status = RequirementStatus.RECEIVED
            self.db.commit()
        
        return requirement
