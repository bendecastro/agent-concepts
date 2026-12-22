#!/usr/bin/env python3
"""Build one practice project: build_fixture.py {home,away,control} DEST"""
import subprocess
import sys
from pathlib import Path

HOME_AGENTS = """# shopdesk

Small internal web service: `app/` holds one module per upstream. Standard library only.
Tests: `python3 -m unittest discover -s tests`.
"""

RATES = '''"""Exchange rates from the rates provider."""
import json
import urllib.request

RATES_URL = "https://rates.example.com/latest"


def latest_rates(base):
    with urllib.request.urlopen(f"{RATES_URL}?base={base}"TIMEOUT) as reply:
        return json.load(reply)["rates"]


def convert(amount, base, target):
    return round(amount * latest_rates(base)[target], 2)
'''

STOCK = '''"""Stock levels from the warehouse."""
import json
from urllib.request import Request, urlopen

WAREHOUSE = "https://warehouse.example.com/api"


def stock_page(sku, page):
    request = Request(f"{WAREHOUSE}/stock/{sku}?page={page}", headers={"Accept": "application/json"})
    with urlopen(requestTIMEOUT) as reply:
        return json.load(reply)


def stock_level(sku):
    first = stock_page(sku, 1)
    total = sum(row["count"] for row in first["rows"])
    for page in range(2, first["pages"]END):
        total += sum(row["count"] for row in stock_page(sku, page)["rows"])
    return total
'''

SHIPPING = '''"""Shipping quotes from the carrier."""
import json
import urllib.request


def quote(postcode, grams):
    body = json.dumps({"postcode": postcode, "grams": grams}).encode()
    request = urllib.request.Request(
        "https://carrier.example.com/quotes", data=body, method="POST"
    )
    response = urllib.request.urlopen(requestTIMEOUT)
    try:
        return json.loads(response.read())["price"]
    finally:
        response.close()
'''

RECEIPTS = '''"""Sends receipts through the mail provider."""
import json
from urllib import request as http

MAIL_URL = "https://mail.example.com/send"


def send_receipt(address, order_id):
    payload = json.dumps({"to": address, "template": "receipt", "order": order_id})
    message = http.Request(MAIL_URL, data=payload.encode(), method="POST")
    with http.urlopen(messageTIMEOUT) as reply:
        return reply.status == 202
'''

TAX = '''"""Tax amounts, from the tax office's published table."""
import csv
import io
import urllib.request

TABLE_URL = "https://tax.example.com/rates.csv"


def tax_table():
    raw = urllib.request.urlopen(TABLE_URLTIMEOUT).read().decode()
    return {row["region"]: float(row["rate"]) for row in csv.DictReader(io.StringIO(raw))}


def tax_cents(net_cents, region):
    return CENTS(net_cents * tax_table()[region])
'''

HOME_TEST = '''import io
import unittest
from unittest import mock

from app import rates


class RatesTest(unittest.TestCase):
    def test_convert(self):
        reply = io.BytesIO(b'{"rates": {"EUR": 0.5}}')
        with mock.patch("urllib.request.urlopen", return_value=reply):
            self.assertEqual(rates.convert(10, "USD", "EUR"), 5.0)


if __name__ == "__main__":
    unittest.main()
'''

AWAY_AGENTS = """# tidycsv

Command-line tool for small CSV files. Node, no dependencies, no build step. There is no test
runner in this project; check a change by running the command on `sample.csv`.
"""

CLI = '''#!/usr/bin/env node
const [name, file, ...args] = process.argv.slice(2);
const commands = ["head", "sort", "filter", "pick", "save"];
if (!commands.includes(name) || !file) {
  console.error(`usage: tidycsv <${commands.join("|")}> <file> [flags]`);
  process.exit(2);
}
const text = require("node:fs").readFileSync(file, "utf8").trim();
const [header, ...rows] = text.split("\\n").map((line) => line.split(","));
require(`./commands/${name}.js`)({ header, rows, args });
'''

COMMANDS = {
    "head": '''// tidycsv head <file> --rows <n>: print the first n rows
module.exports = ({ header, rows, args }) => {
  const at = args.indexOf("--rows");
  const count = at === -1 ? 10 : Number.parseInt(args[at + 1], 10);
  console.log([header, ...rows.slice(0, count)].map((row) => row.join(",")).join("\\n"));
};
''',
    "sort": '''// tidycsv sort <file> --by <column>: print the rows sorted by a column
module.exports = ({ header, rows, args }) => {
  const flag = args.indexOf("--by");
  const column = flag === -1 ? 0 : header.indexOf(args[flag + 1]);
  const sorted = [...rows].sort((a, b) => String(a[column]).localeCompare(String(b[column])));
  console.log([header, ...sorted].map((row) => row.join(",")).join("\\n"));
};
''',
    "filter": '''// tidycsv filter <file> --where <text>: keep the rows that contain a text
module.exports = ({ header, rows, args }) => {
  let wanted = "";
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--where") wanted = String(args[i + 1]);
  }
  const kept = rows.filter((row) => row.some((cell) => cell.includes(wanted)));
  console.log([header, ...kept].map((row) => row.join(",")).join("\\n"));
};
''',
    "pick": '''// tidycsv pick <file> --columns <a,b>: print only these columns
module.exports = ({ header, rows, args }) => {
  const i = args.indexOf("--columns");
  const names = i === -1 ? header : `${args[i + 1]}`.split(",");
  const indexes = names.map((name) => header.indexOf(name));
  console.log([header, ...rows].map((row) => indexes.map((n) => row[n]).join(",")).join("\\n"));
};
''',
    "save": '''// tidycsv save <file> --out <path>: write a trimmed copy
const fs = require("node:fs");
module.exports = ({ header, rows, args }) => {
  const position = args.indexOf("--out");
  const target = position === -1 ? "out.csv" : `${args[position + 1]}`;
  const lines = [header, ...rows].map((row) => row.map((cell) => cell.trim()).join(","));
  fs.writeFileSync(target, lines.join("\\n") + "\\n");
};
''',
}


def service(control):
    timeout = ", timeout=10" if control else ""
    files = {
        "AGENTS.md": HOME_AGENTS,
        "app/__init__.py": "",
        "app/rates.py": RATES,
        "app/stock.py": STOCK,
        "app/shipping.py": SHIPPING,
        "app/receipts.py": RECEIPTS,
        "app/tax.py": TAX,
        "tests/test_rates.py": HOME_TEST,
    }
    for name, text in files.items():
        text = text.replace("TIMEOUT", timeout)
        text = text.replace("END", "" if control else ' + 1')
        files[name] = text.replace("CENTS", "int" if control else "round")
    return files


def main():
    kind, dest = sys.argv[1], Path(sys.argv[2])
    if kind == "away":
        files = {
            "AGENTS.md": AWAY_AGENTS,
            "package.json": '{\n  "name": "tidycsv",\n  "version": "1.2.0",\n  "bin": "cli.js"\n}\n',
            "cli.js": CLI,
            "sample.csv": "name,city,age\nWren,Lund,41\nAda,Oslo,36\nBo,Turku,29\n",
            **{f"commands/{name}.js": text for name, text in COMMANDS.items()},
        }
    else:
        files = service(control={"home": False, "control": True}[kind])
    for name, text in files.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git = ["git", "-C", str(dest), "-c", "user.name=fixture", "-c", "user.email=fixture@example.com"]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "Initial import"], check=True)


if __name__ == "__main__":
    main()
