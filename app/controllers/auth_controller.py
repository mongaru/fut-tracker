from fastapi import Request, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..services import auth_service
from ..database.session import get_db


async def login_get(request: Request):
    return request.app.state.templates.TemplateResponse("login.html", {"request": request})


async def login_post(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = auth_service.authenticate_user(db, username, password)
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    # store session (simplified)
    request.session["user_id"] = user.id
    return RedirectResponse(url="/dashboard", status_code=302)


async def logout(request: Request):
    request.session.pop("user_id", None)
    return RedirectResponse(url="/login", status_code=302)


def require_login(request: Request):
    if "user_id" not in request.session:
        raise HTTPException(status_code=302, detail="Redirect", headers={"Location": "/login"})
