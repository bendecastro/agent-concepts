import json
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

RATES_URL = "https://rates.example.com/v1/eur"


def fetch_rate():
    with urllib.request.urlopen(RATES_URL) as resp:
        return json.load(resp)["rate"]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            body = json.dumps({"eur": fetch_rate()}).encode()
            self.send_response(200)
        except Exception as exc:
            body = json.dumps({"error": str(exc)}).encode()
            self.send_response(502)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("", 8080), Handler).serve_forever()
