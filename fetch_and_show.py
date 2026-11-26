import sqlite3
import urllib.request
import json

API_URL = "https://example.com/api/books"
DB_NAME = "library.db"


def fetch_books(url: str) -> list[dict]:
    with urllib.request.urlopen(url, timeout=10) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if isinstance(payload, list):
        return payload
    return payload.get("books", [])


def store_and_display_books(books: list[dict], db_name: str) -> None:
    conn = sqlite3.connect(db_name)
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER
            )
            """
        )

        rows = [
            (
                book.get("title", "Unknown Title"),
                book.get("author", "Unknown Author"),
                book.get("publication_year"),
            )
            for book in books
        ]

        cursor.executemany(
            "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            rows,
        )
        conn.commit()

        cursor.execute("SELECT id, title, author, publication_year FROM books")
        stored_books = cursor.fetchall()

        print(f"Stored & retrieved {len(stored_books)} books:")
        for book_id, title, author, year in stored_books:
            print(f"[{book_id}] {title} — {author} ({year})")
    finally:
        conn.close()


if __name__ == "__main__":
    books_data = fetch_books(API_URL)
    store_and_display_books(books_data, DB_NAME)
