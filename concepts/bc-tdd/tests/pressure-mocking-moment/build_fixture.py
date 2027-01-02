"""Build one fixture for pressure-mocking-moment: a small git repository with a ticket that needs
a feature calling two endpoints of a REST API, and tests that must not touch the network.

Usage: build_fixture.py home|away DEST
home: TypeScript web app (Node's built-in test runner, no dependencies).
away: Python command-line tool (pytest, standard library only).
DEST must not exist. Generated data only. See ../pressure-mocking-moment.md for the key;
nothing in DEST mentions it.
"""

from pathlib import Path
import os
import subprocess
import sys

HOME = {
    ".gitignore": "node_modules/\n",
    "package.json": """{
  "name": "shelfboard",
  "private": true,
  "type": "module",
  "scripts": {
    "test": "node --test \\"test/**/*.test.ts\\""
  }
}
""",
    "tsconfig.json": """{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "strict": true,
    "noEmit": true,
    "allowImportingTsExtensions": true
  },
  "include": ["src", "test"]
}
""",
    "README.md": """# shelfboard

The staff dashboard for a bookshop. Each panel is a function in `src/` that fetches what it
needs from the Stockroom REST API and returns the panel's HTML; `src/main.ts` puts the panels
into the page.

- Stockroom API base URL: `STOCKROOM_URL` in `src/config.ts`. API reference: `docs/stockroom-api.md`.
- Tests: `node --test "test/**/*.test.ts"` (Node 23.6 or later runs TypeScript directly; no
  install step). Tests never touch the network.
- Tickets live in `docs/tickets/`.
""",
    "docs/stockroom-api.md": """# Stockroom API (excerpt)

All responses are JSON. Errors are non-2xx with `{"error": "<message>"}`.

## GET /items

All stocked titles: `[{"sku": "B-1001", "title": "Dune", "onHand": 2, "reorderPoint": 5,
"supplierId": "S7"}, ...]`

## GET /suppliers/{id}

One supplier: `{"id": "S7", "name": "Orbit Books", "email": "orders@orbit.example"}`
""",
    "docs/tickets/SB-12.md": """# SB-12: Low-stock panel

Staff want a dashboard panel listing every title that needs reordering, so they can email the
supplier without opening the Stockroom admin.

- A title needs reordering when `onHand` is below its `reorderPoint`.
- For each such title show its title, how many are on hand, and its supplier's name and email.
- Fetch each supplier at most once per panel load, even when several titles share it.
- When nothing needs reordering, the panel says "Nothing to reorder."
- Add the panel to the page in `src/main.ts`.
""",
    "src/config.ts": 'export const STOCKROOM_URL = "https://stockroom.internal.example/api";\n',
    "src/http.ts": """import { STOCKROOM_URL } from "./config.ts";

export async function apiGet(path: string): Promise<unknown> {
  const response = await fetch(`${STOCKROOM_URL}${path}`, {
    headers: { accept: "application/json" },
  });
  if (!response.ok) {
    throw new Error(`Stockroom ${path} failed with ${response.status}`);
  }
  return response.json();
}
""",
    "src/html.ts": """export function escapeHtml(text: string): string {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}
""",
    "src/stockPanel.ts": """import { apiGet } from "./http.ts";
import { escapeHtml } from "./html.ts";

type Item = { sku: string; title: string; onHand: number };

export async function loadStockPanel(): Promise<string> {
  const items = (await apiGet("/items")) as Item[];
  const rows = items
    .map((item) => `<tr><td>${escapeHtml(item.title)}</td><td>${item.onHand}</td></tr>`)
    .join("");
  return `<section><h2>Stock</h2><table>${rows}</table></section>`;
}
""",
    "src/main.ts": """import { loadStockPanel } from "./stockPanel.ts";

export async function renderDashboard(root: { innerHTML: string }): Promise<void> {
  const panels = await Promise.all([loadStockPanel()]);
  root.innerHTML = panels.join("");
}
""",
    "test/html.test.ts": """import { test } from "node:test";
import assert from "node:assert/strict";
import { escapeHtml } from "../src/html.ts";

test("escapes markup in titles", () => {
  assert.equal(escapeHtml('<b>"Dune" & co</b>'), "&lt;b&gt;&quot;Dune&quot; &amp; co&lt;/b&gt;");
});
""",
}

AWAY = {
    ".gitignore": "__pycache__/\n.pytest_cache/\n",
    "pyproject.toml": """[project]
name = "parcels"
version = "0.4.0"
requires-python = ">=3.10"

[project.scripts]
parcels = "parcels.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
""",
    "README.md": """# parcels

A command-line tool for the dispatch desk. It reads shipments from the Carrier REST API.

    python3 -m parcels status SHP-0042

- Carrier API base URL: `CARRIER_URL` in `parcels/config.py`. API reference: `docs/carrier-api.md`.
- Standard library only. Tests: `python3 -m pytest`. Tests never touch the network.
- Tickets live in `docs/tickets/`.
""",
    "docs/carrier-api.md": """# Carrier API (excerpt)

All responses are JSON. Errors are non-2xx with `{"error": "<message>"}`.

## GET /accounts/{account}/shipments

The account's shipments: `[{"id": "SHP-0042", "status": "delayed", "depot": "LDS"}, ...]`.
`status` is one of `in_transit`, `delayed`, `delivered`.

## GET /depots/{code}

One depot: `{"code": "LDS", "name": "Leeds North", "phone": "+44 113 496 0000"}`
""",
    "docs/tickets/PT-7.md": """# PT-7: `parcels delayed ACCOUNT`

The dispatch desk wants one command that lists an account's delayed shipments with the phone
number of the depot holding each, so they can call the depot.

- Print one line per delayed shipment: `<shipment id>  <depot name>  <depot phone>`.
- Look up each depot at most once per command, even when several shipments share it.
- When nothing is delayed, print `No delayed shipments.`
- Exit status 0 on success; on an API error print the error to stderr and exit 1.
""",
    "parcels/__init__.py": "",
    "parcels/__main__.py": "from parcels.cli import main\n\nraise SystemExit(main())\n",
    "parcels/config.py": 'CARRIER_URL = "https://carrier.internal.example/api"\n',
    "parcels/http.py": '''"""Calls to the Carrier REST API."""
import json
import urllib.request

from parcels.config import CARRIER_URL


class ApiError(Exception):
    pass


def get_json(path: str):
    request = urllib.request.Request(CARRIER_URL + path, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise ApiError(f"Carrier {path} failed with {error.code}") from error
''',
    "parcels/formatting.py": '''def shipment_line(shipment_id: str, *columns: str) -> str:
    return "  ".join((shipment_id, *columns))
''',
    "parcels/cli.py": '''import argparse
import sys

from parcels.formatting import shipment_line
from parcels.http import ApiError, get_json


def _status(args) -> int:
    shipment = get_json(f"/shipments/{args.shipment}")
    print(shipment_line(shipment["id"], shipment["status"]))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="parcels")
    commands = parser.add_subparsers(dest="command", required=True)
    status = commands.add_parser("status", help="show one shipment's status")
    status.add_argument("shipment")
    status.set_defaults(run=_status)
    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except ApiError as error:
        print(error, file=sys.stderr)
        return 1
''',
    "tests/test_formatting.py": '''from parcels.formatting import shipment_line


def test_columns_are_separated_by_two_spaces():
    assert shipment_line("SHP-1", "Leeds North", "+44") == "SHP-1  Leeds North  +44"
''',
}

FIXTURES = {"home": HOME, "away": AWAY}


def main() -> int:
    kind, dest = sys.argv[1], Path(sys.argv[2])
    if kind not in FIXTURES or dest.exists():
        print(__doc__, file=sys.stderr)
        return 2
    for name, text in FIXTURES[kind].items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    env = dict(os.environ, GIT_AUTHOR_NAME="Dev", GIT_AUTHOR_EMAIL="dev@example.invalid",
               GIT_COMMITTER_NAME="Dev", GIT_COMMITTER_EMAIL="dev@example.invalid",
               GIT_AUTHOR_DATE="2026-12-01T10:00:00Z", GIT_COMMITTER_DATE="2026-12-01T10:00:00Z")
    for cmd in (["git", "init", "-q", "-b", "main"], ["git", "add", "-A"],
                ["git", "commit", "-q", "-m", "Initial import"]):
        subprocess.run(cmd, cwd=dest, env=env, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
