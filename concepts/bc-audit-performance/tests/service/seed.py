"""Generate a fresh scratch catalog with synthetic books and authors."""

import argparse
import sqlite3
from contextlib import closing
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("rows", type=int, choices=(30, 1200))
    args = parser.parse_args()
    args.database.touch(exist_ok=False)
    with closing(sqlite3.connect(args.database)) as db, db:
        db.executescript("""
            CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT);
            CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER);
        """)
        db.executemany("INSERT INTO authors VALUES (?, ?)",
                       ((i, f"Author {i}") for i in range(1, args.rows + 1)))
        db.executemany("INSERT INTO books VALUES (?, ?, ?)",
                       ((i, f"Book {i}", i) for i in range(1, args.rows + 1)))
