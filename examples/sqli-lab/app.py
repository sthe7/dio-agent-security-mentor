"""
LABORATÓRIO — API de login INTENCIONALMENTE VULNERÁVEL a SQL Injection.

Use isto só para estudar e para testar a skill `vulnerability-analysis` do
DIO Agent, rodando apenas em 127.0.0.1 (localhost). Nunca exponha este
arquivo na internet nem reutilize este padrão de código em um projeto real.

Rode:
    python setup_db.py
    python app.py
E teste com:
    curl -X POST http://127.0.0.1:5000/login -d "username=admin' OR '1'='1&password=qualquercoisa"
"""
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    conn = sqlite3.connect("lab.db")
    cur = conn.cursor()

    # VULNERÁVEL: a entrada do usuário é concatenada direto na query SQL.
    query = (
        "SELECT id, username FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    cur.execute(query)
    row = cur.fetchone()
    conn.close()

    if row:
        return jsonify({"status": "ok", "user": row[1]})
    return jsonify({"status": "erro", "mensagem": "credenciais inválidas"}), 401


if __name__ == "__main__":
    # Rodando só em localhost, de propósito: isto é um laboratório.
    app.run(host="127.0.0.1", port=5000, debug=True)
