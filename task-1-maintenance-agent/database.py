"""SQLite storage."""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "maintenance.db"


def save(record, path=DB_PATH):
    Path(path).parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS maintenance_complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            created_at TEXT NOT NULL)""")
        # Placeholders (?) prevent SQL injection.
        cursor = conn.execute(
            "INSERT INTO maintenance_complaints (complaint, category, priority, created_at) "
            "VALUES (?, ?, ?, ?)",
            (record["complaint"], record["category"], record["priority"],
             datetime.now(timezone.utc).isoformat(timespec="seconds")),
        )
        return cursor.lastrowid
