from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_billing():
    """List billing"""
    return {"message": "Billing list"}