from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_documents():
    """List documents"""
    return {"message": "Document management system"}

@router.post("/upload")
def upload_document():
    """Upload document"""
    return {"message": "Document uploaded"}