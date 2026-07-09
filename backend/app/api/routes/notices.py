from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_notices():
    """List notices"""
    return {"message": "Notices list"}