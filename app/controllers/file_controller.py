from fastapi import Request, Depends, Form, UploadFile, File, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..database.session import get_db
from ..services import file_service
import os, shutil


def list_files(request: Request, db: Session = Depends(get_db)):
    files = file_service.list_files(db)
    return request.app.state.templates.TemplateResponse(
        "files/list.html", {"request": request, "files": files}
    )


def upload_page(request: Request):
    return request.app.state.templates.TemplateResponse("files/upload.html", {"request": request})


def upload_file(
    request: Request,
    csv_file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    # save file
    dest = os.path.join("app/uploads/csv", csv_file.filename)
    with open(dest, "wb") as f:
        shutil.copyfileobj(csv_file.file, f)
    file_service.create_file_record(db, filename=csv_file.filename, path=dest)
    return RedirectResponse("/files", status_code=302)


def ingest_file(request: Request, file_id: int, db: Session = Depends(get_db)):
    from ..services import ingest_service
    f = file_service.get_file(db, file_id)
    if not f:
        raise HTTPException(404, "File not found")
    count = ingest_service.ingest_csv(db, f.path)
    f.status = "ingested"
    db.commit()
    return {"status": "ok", "count": count}
