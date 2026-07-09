from sqlalchemy.orm import Session
from app.models.query import Query, QueryStatus, QueryPriority
from app.models.document import Document
import uuid
from datetime import datetime

class QueryService:
    """
    Service for managing queries
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_query(self, client_id: int, engagement_id: int, area: str, 
                    query_text: str, raised_by: int, priority: str = "medium") -> Query:
        """
        Create a new query
        """
        query = Query(
            query_id=f"QRY-{uuid.uuid4().hex[:8].upper()}",
            client_id=client_id,
            engagement_id=engagement_id,
            area=area,
            query_text=query_text,
            raised_by=raised_by,
            priority=QueryPriority(priority),
            status=QueryStatus.RAISED
        )
        self.db.add(query)
        self.db.commit()
        return query
    
    def update_status(self, query_id: int, status: str) -> Query:
        """
        Update query status
        """
        query = self.db.query(Query).filter(Query.id == query_id).first()
        if query:
            query.status = QueryStatus(status)
            self.db.commit()
        return query
    
    def add_response(self, query_id: int, response: str) -> Query:
        """
        Add client response to query
        """
        query = self.db.query(Query).filter(Query.id == query_id).first()
        if query:
            query.client_response = response
            query.response_date = datetime.utcnow()
            query.status = QueryStatus.RESPONDED
            self.db.commit()
        return query
    
    def close_query(self, query_id: int, closure_remarks: str) -> Query:
        """
        Close a query
        """
        query = self.db.query(Query).filter(Query.id == query_id).first()
        if query:
            query.status = QueryStatus.CLOSED
            query.closure_remarks = closure_remarks
            query.closed_date = datetime.utcnow()
            self.db.commit()
        return query
    
    def get_open_queries(self, engagement_id: int) -> list:
        """
        Get all open queries for an engagement
        """
        return self.db.query(Query).filter(
            Query.engagement_id == engagement_id,
            Query.status.in_([QueryStatus.RAISED, QueryStatus.ACKNOWLEDGED, QueryStatus.IN_PROGRESS])
        ).all()
