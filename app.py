"""
app_secure.py — mesma aplicação, mas CORRIGIDA contra SQL Injection.

Diferença em relação ao app.py vulnerável:
  - A query NÃO é montada por concatenação/f-string.
  - O valor digitado pelo usuário é passado separadamente, como parâmetro,
    usando '?' como placeholder. O driver sqlite3 cuida de escapar o valor
    corretamente, então ele é sempre tratado como DADO, nunca como parte
    do comando SQL.

Isso é chamado de "consulta parametrizada" ou "prepared statement" e é a
forma correta e recomendada de evitar SQL Injection — bem mais robusta do
que tentar "filtrar" ou "sanitizar" manualmente o texto digitado pelo
usuário (blacklist de aspas, de palavras como UNION/SELECT, etc.), que é
uma abordagem frágil e frequentemente contornável.

Execute 'python db.py' antes de rodar este arquivo, para criar o banco.
"""

import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)
DB_NAME = "lab.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE released = 1")
    produtos = cur.fetchall()
    conn.close()
    return render_template("index.html", produtos=produtos, categoria=None, erro=None)


@app.route("/filter")
def filter_by_category():
    """
    Rota corrigida: usa consulta parametrizada.

    Tente os mesmos payloads que funcionavam no app.py vulnerável, por
    exemplo:

        /filter?category=Gifts'--
        /filter?category=Gifts' OR '1'='1

    Eles não vão mais causar erro de SQL nem revelar produtos ocultos —
    o apóstrofo (') é tratado como um caractere normal do texto buscado,
    e não como parte do comando SQL. O resultado será simplesmente
    "nenhum produto encontrado", porque não existe categoria com esse
    nome literal.
    """
    categoria = request.args.get("category", "")

    conn = get_db_connection()
    cur = conn.cursor()

    # --- CONSULTA SEGURA (parametrizada) ---
    # O '?' é um placeholder; o valor de 'categoria' é passado à parte,
    # nunca é interpolado diretamente na string SQL.
    query = "SELECT * FROM products WHERE category = ? AND released = 1"

    produtos = []
    erro = None
    try:
        cur.execute(query, (categoria,))
        produtos = cur.fetchall()
    except sqlite3.Error as e:
        erro = f"Erro SQL: {e}"
    finally:
        conn.close()

    # Mostramos a query "modelo" (com o placeholder) e o valor recebido
    # separadamente, só para fins didáticos — para deixar claro que o
    # valor do usuário nunca entra na string do comando SQL.
    query_exibida = f"{query}   -- parâmetro enviado separadamente: {categoria!r}"

    return render_template(
        "index.html", produtos=produtos, categoria=categoria, erro=erro, query_executada=query_exibida
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
