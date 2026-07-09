from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_requirements():
    """List requirements"""
    return {"message": "Requirements list"}

@router.post("/generate")
def generate_requirement_list():
    """Generate requirement list"""
    return {"message": "LR generated"}