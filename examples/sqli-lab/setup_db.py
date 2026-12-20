"""Cria o banco de dados de laboratório usado pelo app.py / app_fixed.py.

Rode uma vez: python setup_db.py
Isso cria (ou recria) o arquivo lab.db com uma tabela de usuários de teste.
"""
import sqlite3

conn = sqlite3.connect("lab.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS users")
cur.execute(
    """
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    )
    """
)
cur.executemany(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    [
        ("admin", "s3nhaSuperSecreta123"),
        ("estudante", "dio2026"),
    ],
)
conn.commit()
conn.close()

print("lab.db criado com 2 usuários de teste (admin / estudante).")
