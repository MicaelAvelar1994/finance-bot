from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.get("/telegram")
async def telegram_login(request: Request):

    data = dict(request.query_params)

    user_id = data.get("id")

    # 🔐 salva sessão
    request.session["user_id"] = user_id

    # redirect limpo (SEM parâmetros)
    return RedirectResponse("/dashboard")