"""
app.py — laboratório didático de SQL Injection (filtro de categoria).

ATENÇÃO: este código contém uma vulnerabilidade de SQL Injection DE PROPÓSITO,
para fins de estudo, reproduzindo o cenário clássico do laboratório da
PortSwigger "SQL injection vulnerability in WHERE clause allowing retrieval
of hidden data". NÃO use este padrão de código (concatenação de strings em
SQL) em aplicações reais.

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
    """Página inicial: lista apenas os produtos liberados (released = 1)."""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM products WHERE released = 1")
    produtos = cur.fetchall()
    conn.close()
    return render_template("index.html", produtos=produtos, categoria=None, erro=None)


@app.route("/filter")
def filter_by_category():
    """
    Rota vulnerável: filtra produtos por categoria.

    A consulta é montada por concatenação de strings, exatamente como no
    laboratório original da PortSwigger, o que permite injeção de SQL via
    o parâmetro 'category'. Exemplo de exploit clássico:

        /filter?category=Gifts' UNION SELECT id, name, 'x', 1 FROM products WHERE released=0--

    ou, para o caso mais simples (retornar todos os produtos, liberados
    ou não):

        /filter?category=Gifts'--
    """
    categoria = request.args.get("category", "")

    conn = get_db_connection()
    cur = conn.cursor()

    # --- CONSULTA VULNERÁVEL (propositalmente) ---
    query = f"SELECT * FROM products WHERE category = '{categoria}' AND released = 1"

    produtos = []
    erro = None
    try:
        cur.execute(query)
        produtos = cur.fetchall()
    except sqlite3.Error as e:
        # Em uma aplicação real, nunca exponha o erro de SQL ao usuário.
        # Aqui deixamos visível de propósito para fins didáticos.
        erro = f"Erro SQL: {e}"
    finally:
        conn.close()

    return render_template(
        "index.html", produtos=produtos, categoria=categoria, erro=erro, query_executada=query
    )


if __name__ == "__main__":
    # debug=True apenas para fins de laboratório/estudo local.
    app.run(debug=True, port=5000)
