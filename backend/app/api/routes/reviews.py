from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_reviews():
    """List reviews"""
    return {"message": "Reviews list"}

@router.post("/")
def create_review():
    """Create review"""
    return {"message": "Review created"}