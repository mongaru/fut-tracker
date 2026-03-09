from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from .routers import api_routes, html_routes
from .config import settings

app = FastAPI(title="FUT Tracker")

# session middleware for simple auth
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

# mount static directory
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# templates
templates = Jinja2Templates(directory="app/templates")
# make accessible via request.app.state
app.state.templates = templates

# include routers
app.include_router(html_routes.router)
app.include_router(api_routes.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "FUT Tracker API"}
