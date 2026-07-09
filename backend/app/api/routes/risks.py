from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_risks():
    """List risks"""
    return {"message": "Risks list"}