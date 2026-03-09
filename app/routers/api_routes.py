from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from ..controllers import user_controller, file_controller, ingest_controller
from ..database.session import get_db

router = APIRouter()

# user CRUD
@router.get("/users")
def api_list_users(db: Session = Depends(get_db)):
    from ..services import user_service
    return user_service.get_users(db)

# files
@router.get("/files")
def api_list_files(db: Session = Depends(get_db)):
    from ..services import file_service
    return file_service.list_files(db)

@router.post("/files")
def api_upload_file(csv_file: UploadFile = File(...), db: Session = Depends(get_db)):
    import os, shutil
    dest = os.path.join("app/uploads/csv", csv_file.filename)
    with open(dest, "wb") as f:
        shutil.copyfileobj(csv_file.file, f)
    return file_service.create_file_record(db, filename=csv_file.filename, path=dest)

@router.post("/ingest")
def api_ingest(file_id: int, db: Session = Depends(get_db)):
    from ..services import ingest_service, file_service
    f = file_service.get_file(db, file_id)
    if not f:
        return {"error": "file not found"}
    count = ingest_service.ingest_csv(db, f.path)
    f.status = "ingested"
    db.commit()
    return {"ingested": count}

# results
@router.get("/results")
def api_results(db: Session = Depends(get_db)):
    from ..services import ingest_service
    from ..models import game_result
    return db.query(game_result.GameResult).all()
