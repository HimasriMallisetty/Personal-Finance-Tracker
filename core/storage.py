"""
SQLite persistence for transactions. Every read/write goes through
here — nothing else in the app touches the database directly.
"""
import sqlite3
import os
from datetime import date

import config


def _get_connection():
    os.makedirs(os.path.dirname(config.DB_PATH), exist_ok=True)
    conn = sqlite3.connect(config.DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = _get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('income', 'expense')),
            amount REAL NOT NULL CHECK(amount > 0)
        )
    """)
    conn.commit()
    conn.close()


def add_transaction(txn_date, description, category, txn_type, amount):
    """
    Validates and inserts a transaction. Raises ValueError with a clear
    message on bad input rather than letting a malformed row into the DB.
    """
    if txn_type not in ("income", "expense"):
        raise ValueError(f"Invalid transaction type: {txn_type!r}")
    if amount <= 0:
        raise ValueError(f"Amount must be positive, got {amount}")
    if not description.strip():
        raise ValueError("Description cannot be empty")

    conn = _get_connection()
    cursor = conn.execute(
        "INSERT INTO transactions (date, description, category, type, amount) "
        "VALUES (?, ?, ?, ?, ?)",
        (txn_date, description.strip(), category, txn_type, amount),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def list_transactions(limit=None):
    """Returns all transactions, most recent date first."""
    conn = _get_connection()
    query = "SELECT * FROM transactions ORDER BY date DESC, id DESC"
    if limit:
        query += f" LIMIT {int(limit)}"
    rows = conn.execute(query).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def delete_transaction(txn_id):
    conn = _get_connection()
    cursor = conn.execute("DELETE FROM transactions WHERE id = ?", (txn_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


def reset_db():
    """Wipes all transactions — used by tests, not exposed in the UI."""
    conn = _get_connection()
    conn.execute("DELETE FROM transactions")
    conn.commit()
    conn.close()
