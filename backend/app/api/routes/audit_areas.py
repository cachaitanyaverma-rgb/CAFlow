from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_audit_areas():
    """List audit areas"""
    return {"message": "Audit areas list"}