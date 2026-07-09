from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_templates():
    """List templates"""
    return {"message": "Templates list"}