from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class UploadedFileBase(BaseModel):
    filename: str


class UploadedFileCreate(UploadedFileBase):
    pass


class UploadedFileRead(UploadedFileBase):
    id: int
    path: str
    version: int
    uploaded_at: datetime
    status: str

    class Config:
        orm_mode = True
