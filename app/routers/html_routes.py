from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.responses import RedirectResponse
from ..controllers import auth_controller, user_controller, file_controller, ingest_controller

router = APIRouter()

# authentication
router.add_api_route("/login", auth_controller.login_get, methods=["GET"])
router.add_api_route("/login", auth_controller.login_post, methods=["POST"])
router.add_api_route("/logout", auth_controller.logout, methods=["GET"])

# root redirection/protection
@router.get("/")
def root(request: Request, _=Depends(auth_controller.require_login)):
    # if user not logged in, require_login will raise and redirect
    return RedirectResponse(url="/dashboard", status_code=302)

# dashboard
@router.get("/dashboard")
def dashboard(request: Request, _=Depends(auth_controller.require_login)):
    return request.app.state.templates.TemplateResponse("dashboard.html", {"request": request})

# users pages
def _auth():
    return Depends(auth_controller.require_login)

router.add_api_route("/users", user_controller.list_users, methods=["GET"], dependencies=[Depends(auth_controller.require_login)])
router.add_api_route("/users/create", user_controller.create_user_form, methods=["GET"], dependencies=[Depends(auth_controller.require_login)])
router.add_api_route("/users/create", user_controller.store_user, methods=["POST"], dependencies=[Depends(auth_controller.require_login)])

# files
router.add_api_route("/files", file_controller.list_files, methods=["GET"], dependencies=[Depends(auth_controller.require_login)])
router.add_api_route("/files/upload", file_controller.upload_page, methods=["GET"], dependencies=[Depends(auth_controller.require_login)])
router.add_api_route("/files/upload", file_controller.upload_file, methods=["POST"], dependencies=[Depends(auth_controller.require_login)])
router.add_api_route("/files/ingest/{file_id}", file_controller.ingest_file, methods=["POST"], dependencies=[Depends(auth_controller.require_login)])

# results page
@router.get("/results")
def results_page(request: Request):
    return request.app.state.templates.TemplateResponse("results/list.html", {"request": request})
