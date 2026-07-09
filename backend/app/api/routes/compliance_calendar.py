from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_compliance_calendar():
    """List compliance calendar"""
    return {"message": "Compliance calendar"}