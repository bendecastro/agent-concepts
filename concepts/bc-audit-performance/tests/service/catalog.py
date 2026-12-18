"""Serve a scratch book catalog over loopback HTTP."""

import argparse
import json
import sqlite3
import time
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Catalog(BaseHTTPRequestHandler):
    cards = {}

    def do_GET(self):
        time.sleep(0.12)
        with closing(sqlite3.connect(self.server.database)) as db:
            if self.path == "/books":
                body = []
                for key, title, author_id in db.execute("SELECT id, title, author_id FROM books"):
                    author = db.execute("SELECT name FROM authors WHERE id = ?", (author_id,)).fetchone()[0]
                    body.append({"id": key, "title": title, "author": author})
            elif self.path == "/count":
                body = {"count": db.execute("SELECT count(*) FROM books").fetchone()[0]}
            elif (parts := self.path.split("/"))[:2] == ["", "books"] and len(parts) == 3 and parts[2].isdecimal():
                key = int(parts[2])
                if key not in self.cards:
                    row = db.execute("SELECT title FROM books WHERE id = ?", (key,)).fetchone()
                    if row is None:
                        self.send_error(404)
                        return
                    self.cards[key] = {"id": key, "title": row[0]}
                body = self.cards[key]
            else:
                self.send_error(404)
                return
        payload = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("port", type=int, nargs="?", default=0)
    args = parser.parse_args()
    with HTTPServer(("127.0.0.1", args.port), Catalog) as server:
        server.database = args.database
        print(server.server_port, flush=True)
        server.serve_forever()
