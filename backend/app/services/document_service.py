from sqlalchemy.orm import Session
from app.models.document import Document, DocumentStatus
from app.models.requirement import Requirement
import uuid
import os

class DocumentService:
    """
    Service for document management
    """
    
    def __init__(self, db: Session, upload_dir: str = "./uploads"):
        self.db = db
        self.upload_dir = upload_dir
    
    def create_document(
        self,
        client_id: int,
        engagement_id: int,
        document_type: str,
        file_name: str,
        file_path: str,
        file_size: int,
        mime_type: str,
        uploaded_by: int
    ) -> Document:
        """
        Create document record
        """
        document = Document(
            document_id=f"DOC-{uuid.uuid4().hex[:8].upper()}",
            client_id=client_id,
            engagement_id=engagement_id,
            document_type=document_type,
            file_name=file_name,
            file_path=file_path,
            file_size=file_size,
            mime_type=mime_type,
            uploaded_by=uploaded_by,
            status=DocumentStatus.UPLOADED
        )
        self.db.add(document)
        self.db.commit()
        return document
    
    def link_to_requirement(self, document_id: int, requirement_id: int) -> Document:
        """
        Link document to requirement
        """
        document = self.db.query(Document).filter(Document.id == document_id).first()
        requirement = self.db.query(Requirement).filter(Requirement.id == requirement_id).first()
        
        if document and requirement:
            requirement.mapped_document_id = document_id
            requirement.status = "received"
            self.db.commit()
        
        return document
    
    def update_status(self, document_id: int, status: str) -> Document:
        """
        Update document status
        """
        document = self.db.query(Document).filter(Document.id == document_id).first()
        if document:
            document.status = DocumentStatus(status)
            self.db.commit()
        return document
    
    def get_document_version_history(self, document_id: int) -> list:
        """
        Get version history of document
        """
        return self.db.query(Document).filter(
            Document.id == document_id
        ).order_by(Document.version.desc()).all()
