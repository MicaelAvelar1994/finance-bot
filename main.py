from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from app.api.ws import router as ws_router

import os
from dotenv import load_dotenv

from app.api.finance import router as finance_router
from app.api.dashboard import router as dashboard_router
from app.api.auth import router as auth_router
from app.database.init_db import init_db

init_db()

# ======================
# ENV
# ======================
load_dotenv()

app = FastAPI()

# ======================
# Templates
# ======================
templates = Jinja2Templates(directory="app/templates")

# ======================
# Sessão segura
# ======================
app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY")
)

# ======================
# Static files
# ======================
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# ======================
# Routers
# ======================
app.include_router(finance_router)
app.include_router(dashboard_router)
app.include_router(auth_router)
app.include_router(ws_router)

# ======================
# HOME
# ======================
@app.get("/")
async def home(request: Request):

    user_id = request.session.get("user_id")

    if user_id:
        return RedirectResponse("/dashboard", status_code=303)

    return RedirectResponse("/login", status_code=303)

# ======================
# LOGIN
# ======================
@app.get("/login")
async def login(request: Request):
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )

# ======================
# DASHBOARD
# ======================
@app.get("/dashboard")
async def dashboard(request: Request):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse("/login", status_code=303)

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "user_id": user_id
        }
    )