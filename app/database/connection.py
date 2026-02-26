import sqlite3
from pathlib import Path

DB_PATH = Path("finance.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    return conn


# cria tabela automaticamente ao iniciar
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            tipo TEXT,
            valor REAL,
            descricao TEXT,
            data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

    conn.commit()
    conn.close()


# executa automaticamente quando importar o arquivo
init_db()