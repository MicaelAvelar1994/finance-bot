from fastapi import APIRouter
from app.services.finance_service import (
    calcular_saldo,
    listar_extrato
)
from app.services.finance_service import listar_extrato_periodo


router = APIRouter(prefix="/finance", tags=["Finance"])


@router.get("/saldo/{user_id}")
def saldo(user_id: str):
    return {"saldo": calcular_saldo(user_id)}


@router.get("/extrato/{user_id}")
def extrato(user_id: str):
    return listar_extrato(user_id)

@router.get("/extrato-periodo/{user_id}/{dias}")
def extrato_periodo(user_id: str, dias: int):
    return listar_extrato_periodo(user_id, dias)