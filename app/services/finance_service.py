from app.database.connection import get_connection
from datetime import datetime, timedelta

# ======================================
# CRIAR TABELA (AUTO INIT)
# ======================================
def criar_tabela():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            tipo TEXT NOT NULL,
            valor REAL NOT NULL,
            descricao TEXT,
            data DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# =============================
# SALVAR TRANSAÇÃO
# =============================
def salvar_transacao(user_id, tipo, valor, descricao):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO transacoes (user_id, tipo, valor, descricao)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, tipo, valor, descricao)
    )

    conn.commit()
    conn.close()


# =============================
# CALCULAR SALDO
# =============================
def calcular_saldo(user_id):
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT tipo, valor
        FROM transacoes
        WHERE user_id = ?
        """,
        (user_id,),
    )

    saldo = 0

    for tipo, valor in cursor.fetchall():
        if tipo == "receita":
            saldo += valor
        else:
            saldo -= valor

    conn.close()
    return round(saldo, 2)


# =============================
# LISTAR EXTRATO 
# =============================
def listar_extrato(user_id: str, limite: int = 10):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tipo, valor, descricao, data
        FROM transacoes
        WHERE user_id = ?
        ORDER BY data DESC
        LIMIT ?
    """, (user_id, limite))

    dados = cursor.fetchall()
    conn.close()

    return dados

# ======================================
# LISTAR ÚLTIMAS TRANSAÇÕES
# ======================================
def listar_extrato(user_id: str, limite: int = 10):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT tipo, valor, descricao, data
        FROM transacoes
        WHERE user_id = ?
        ORDER BY data DESC
        LIMIT ?
    """, (user_id, limite))

    dados = cursor.fetchall()
    conn.close()

    return dados

# =============================
# LISTAR DADOS POR PERIODO
# =============================
def listar_extrato_periodo(user_id: str, dias: int):

    conn = get_connection()
    cursor = conn.cursor()

    data_inicio = datetime.now() - timedelta(days=dias)

    cursor.execute("""
        SELECT tipo, valor, descricao, data
        FROM transacoes
        WHERE user_id = ?
        AND datetime(data) >= datetime(?)
        ORDER BY data DESC
    """, (user_id, data_inicio.strftime("%Y-%m-%d %H:%M:%S")))

    rows = cursor.fetchall()
    conn.close()

    return rows
