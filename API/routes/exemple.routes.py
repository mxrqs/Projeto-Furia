from fastapi import APIRouter
from ..services import example_service

router = APIRouter(prefix="/example", tags=["Example"])

@router.get("/")
def get_example():
    return {"message": example_service.get_message()}
