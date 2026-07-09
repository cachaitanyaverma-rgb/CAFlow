from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_working_papers():
    """List working papers"""
    return {"message": "Working papers list"}