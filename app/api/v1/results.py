# placeholder for versioned results APIs
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def read_results():
    return {"msg": "v1 results"}
