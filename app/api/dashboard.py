from fastapi import APIRouter
from app.database.connection import get_connection

router = APIRouter()

@router.get("/dashboard/{user_id}")
def dashboard(user_id: str):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT tipo, valor FROM transacoes WHERE user_id=?",
        (user_id,),
    )

    receitas = 0
    despesas = 0

    for tipo, valor in cursor.fetchall():
        if tipo == "receita":
            receitas += valor
        else:
            despesas += valor

    saldo = receitas - despesas

    conn.close()

    return {
        "saldo": saldo,
        "receitas": receitas,
        "despesas": despesas,
    }