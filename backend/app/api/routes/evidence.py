from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_evidence():
    """List evidence"""
    return {"message": "Evidence list"}