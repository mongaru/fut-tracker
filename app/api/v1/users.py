# placeholder for versioned user APIs
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def read_users():
    return {"msg": "v1 users"}
