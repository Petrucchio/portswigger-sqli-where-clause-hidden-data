"""
db.py — cria e popula o banco SQLite usado pelo laboratório.

Execute este script uma vez antes de iniciar o app.py:
    python db.py
"""

import sqlite3

DB_NAME = "lab.db"


def create_and_seed_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    # Apaga a tabela se já existir, para permitir reexecução do script
    cur.execute("DROP TABLE IF EXISTS products")

    cur.execute(
        """
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            released INTEGER NOT NULL  -- 1 = liberado ao público, 0 = ainda não liberado
        )
        """
    )

    produtos = [
        # --- Categoria: Gifts ---
        ("Fluffy Bunny Plush",     "Gifts", 1),
        ("Scented Candle Set",     "Gifts", 1),
        ("Secret Prototype Mug",   "Gifts", 0),  # não liberado (produto "oculto")

        # --- Categoria: Accessories ---
        ("Leather Wallet",         "Accessories", 1),
        ("Silver Keychain",        "Accessories", 1),
        ("Unreleased Smart Watch", "Accessories", 0),  # não liberado

        # --- Categoria: Clothing ---
        ("Classic T-Shirt",        "Clothing", 1),
        ("Denim Jacket",           "Clothing", 1),
        ("Prototype Sneaker X",    "Clothing", 0),  # não liberado

        # --- Categoria: Electronics ---
        ("Wireless Mouse",         "Electronics", 1),
        ("USB-C Hub",              "Electronics", 1),
        ("Confidential Drone V2",  "Electronics", 0),  # não liberado — alvo típico do exploit
    ]

    cur.executemany(
        "INSERT INTO products (name, category, released) VALUES (?, ?, ?)",
        produtos,
    )

    conn.commit()
    conn.close()
    print(f"Banco '{DB_NAME}' criado e populado com {len(produtos)} produtos.")


if __name__ == "__main__":
    create_and_seed_db()
