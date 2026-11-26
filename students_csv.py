import csv
import sqlite3
from pathlib import Path


def import_users_from_csv(csv_path: str, db_path: str = "users.db") -> int:
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )

        inserted_count = 0
        with path.open(mode="r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                name = (row.get("name") or "").strip()
                email = (row.get("email") or "").strip()
                if not name or not email:
                    continue

                cursor.execute(
                    "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
                    (name, email),
                )
                inserted_count += cursor.rowcount

        conn.commit()
        return inserted_count
    finally:
        conn.close()


if __name__ == "__main__":
    count = import_users_from_csv("users.csv", "users.db")
    print(f"Imported {count} new user record(s) into users.db.")
