import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "jarvis_memory.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    try:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    key TEXT UNIQUE NOT NULL,
                    value TEXT NOT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
    finally:
        conn.close()


def save_memory(key, value):
    clean_key = key.strip().lower()
    clean_value = value.strip()

    if not clean_key or not clean_value:
        return "Both key and value are required."

    conn = get_connection()
    try:
        with conn:
            conn.execute("""
                INSERT INTO memories (key, value)
                VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET
                    value = excluded.value,
                    updated_at = CURRENT_TIMESTAMP
            """, (clean_key, clean_value))
    finally:
        conn.close()

    return f"Saved: {clean_key} = {clean_value}"


def get_memory(key):
    clean_key = key.strip().lower()
    conn = get_connection()
    try:
        cursor = conn.execute(
            "SELECT value FROM memories WHERE key = ?",
            (clean_key,)
        )
        row = cursor.fetchone()
    finally:
        conn.close()

    if row:
        return f"{clean_key}: {row[0]}"
    return f"I don't have anything saved for '{clean_key}'."


def list_memories():
    conn = get_connection()
    try:
        cursor = conn.execute(
            "SELECT key, value FROM memories ORDER BY key ASC"
        )
        rows = cursor.fetchall()
    finally:
        conn.close()

    if not rows:
        return "Memory is empty."

    return "\n".join(f"- {k}: {v}" for k, v in rows)


def delete_memory(key):
    clean_key = key.strip().lower()
    conn = get_connection()
    try:
        with conn:
            cursor = conn.execute(
                "DELETE FROM memories WHERE key = ?",
                (clean_key,)
            )
            deleted = cursor.rowcount
    finally:
        conn.close()

    if deleted > 0:
        return f"Deleted: {clean_key}"
    return f"No memory found for '{clean_key}'."


init_db()
