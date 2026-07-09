from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_queries():
    """List queries"""
    return {"message": "Queries list"}

@router.post("/")
def create_query():
    """Create query"""
    return {"message": "Query created"}