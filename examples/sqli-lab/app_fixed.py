"""
LABORATÓRIO — mesma API de login, agora CORRIGIDA com consulta parametrizada.

O princípio da correção: nunca monte uma query concatenando texto digitado
pelo usuário. Em vez disso, use placeholders (?) e passe os valores
separadamente — o driver do banco trata o dado como dado, nunca como parte
do comando SQL, o que elimina o SQL Injection nesse ponto.

Rode:
    python setup_db.py
    python app_fixed.py
E confirme que o mesmo payload do laboratório vulnerável não funciona mais:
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

    # CORRIGIDO: consulta parametrizada. username e password viajam como
    # dados, nunca como texto interpretado pelo SQL.
    cur.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    row = cur.fetchone()
    conn.close()

    if row:
        return jsonify({"status": "ok", "user": row[1]})
    return jsonify({"status": "erro", "mensagem": "credenciais inválidas"}), 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
