from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_controls():
    """List controls"""
    return {"message": "Controls list"}