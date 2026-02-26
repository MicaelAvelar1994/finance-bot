import sqlite3

conn = sqlite3.connect("finance.db")
cursor = conn.cursor()

try:
    cursor.execute(
        "ALTER TABLE transactions ADD COLUMN categoria TEXT"
    )
    print("✅ Coluna categoria criada!")
except Exception as e:
    print("⚠️ Já existe ou erro:", e)

conn.commit()
conn.close()