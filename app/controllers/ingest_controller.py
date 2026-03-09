from fastapi import Request, Depends
from sqlalchemy.orm import Session
from ..database.session import get_db
from ..services import ingest_service


def ingest_trigger(request: Request, file_id: int, db: Session = Depends(get_db)):
    result = ingest_service.ingest_csv(db, request.query_params.get("path"))
    return {"ingested": result}
