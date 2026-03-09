from fastapi import Request, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..database.session import get_db
from ..services import user_service, auth_service
from ..models.user import User as UserModel
from ..schemas import user_schema
import shutil, os


def list_users(request: Request, db: Session = Depends(get_db)):
    users = user_service.get_users(db)
    return request.app.state.templates.TemplateResponse(
        "users/list.html", {"request": request, "users": users}
    )


def create_user_form(request: Request):
    return request.app.state.templates.TemplateResponse("users/create.html", {"request": request})


def store_user(
    request: Request,
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...),
    image: UploadFile = File(None),
    db: Session = Depends(get_db),
):
    if password != confirm_password:
        raise HTTPException(400, "Passwords do not match")
    hashed = auth_service.hash_password(password)
    new_user = UserModel(username=username, email=email, password_hash=hashed)
    new_user = user_service.create_user(db, new_user)
    # save image
    if image:
        path = os.path.join("app/uploads/users", image.filename)
        with open(path, "wb") as f:
            shutil.copyfileobj(image.file, f)
        new_user.image_path = path
        db.commit()
    return RedirectResponse("/users", status_code=302)
