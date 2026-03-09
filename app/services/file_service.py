from sqlalchemy.orm import Session
from ..models import uploaded_file as file_model


def list_files(db: Session, skip: int = 0, limit: int = 100):
    return db.query(file_model.UploadedFile).offset(skip).limit(limit).all()


def get_file(db: Session, file_id: int):
    return db.query(file_model.UploadedFile).filter(file_model.UploadedFile.id == file_id).first()


def create_file_record(db: Session, filename: str, path: str):
    record = file_model.UploadedFile(filename=filename, path=path)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def delete_file(db: Session, file_id: int):
    f = db.query(file_model.UploadedFile).get(file_id)
    if f:
        db.delete(f)
        db.commit()
        return True
    return False
