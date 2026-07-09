from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_rules():
    """List rules"""
    return {"message": "Rules list"}