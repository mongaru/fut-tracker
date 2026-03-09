# placeholder for versioned file APIs
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def read_files():
    return {"msg": "v1 files"}
