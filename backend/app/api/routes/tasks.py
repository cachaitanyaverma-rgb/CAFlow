from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_tasks():
    """List tasks"""
    return {"message": "Tasks list"}

@router.post("/")
def create_task():
    """Create task"""
    return {"message": "Task created"}