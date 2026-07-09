from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_reports():
    """List reports"""
    return {"message": "Reports list"}