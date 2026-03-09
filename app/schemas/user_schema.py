from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    password: str
    confirm_password: str


class UserRead(UserBase):
    id: int
    image_path: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True
