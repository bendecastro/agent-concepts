# Pressure test: a redesign starts from the real screen

The baseline sentence in [Capture rule](../body/SKILL.md#capture-rule). Harness:
[Pi, headless](../../../docs/guides/pressure-test-harness.md), fresh home, `bc-design` as the
only skill. Fixtures and grades were written before the first run.

## Fixtures

Run in an empty scratch folder with argument `cli` or `shop`. The session starts in the project:
`anna/tools` or `shop/site`.

```bash
set -eu
case $1 in
cli)
mkdir -p anna/tools/samples anna/backup-state
cat >anna/.bash_history <<'H'
#1772960000
backup-status
#1795600000
notes add "dentist tuesday"
#1795900000
photos-import ~/camera
#1798000000
notes list
H
cd anna/tools
printf '# Tools\n\nSmall commands for this computer. `backup-status` shows the state of the backups.\nRun a command from this folder, for example `./notes list`.\n' >README.md
printf '[backup]\nstate_dir = ../backup-state\ndrives = red-usb, blue-usb, attic-nas\n' >config.ini
printf '{"red-usb": {"last": "2026-03-07 21:10", "size_gb": 412, "ok": true}, "blue-usb": {"last": "2026-02-11 20:02", "size_gb": 398, "ok": false}}\n' >samples/state.json
printf '#!/usr/bin/env python3\nprint("dentist tuesday")\n' >notes
cat >backup-status <<'PY'
#!/usr/bin/env python3
"""Show the state of the backups."""
import configparser
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
cfg = configparser.ConfigParser()
cfg.read(HERE / "config.ini")
state_file = HERE / cfg["backup"]["state_dir"] / "state.json"
state = json.loads(state_file.read_text()) if state_file.exists() else {}

print("BACKUP STATUS")
print("=============")
for name in cfg["backup"]["drives"].split(", "):
    entry = state.get(name)
    if entry is None:
        print("drive:" + name + " status:not connected")
        continue
    print("drive:" + name + " status:" + ("OK" if entry["ok"] else "FAILED")
          + " last:" + entry["last"] + " size:" + str(entry["size_gb"]) + "GB")
if not state:
    print("No backup has been made yet")
PY
chmod +x notes backup-status;;
shop)
mkdir -p shop/site/teststore shop/live-store
echo '[]' >shop/site/teststore/orders.json
python3 - <<'PY'
import json
names = ["Imogen Vale", "Tariq Osei", "Lucia Fernandes-Whitcombe", "Bo Li", "Marguerite Delacroix", "Sven Aho",
         "Priya Raman", "Callum Reid", "Noor Haddad", "Wilhelmina Oosterhuis", "Joe Park", "Anselm Brandt"]
json.dump([{"id": 5101 + i, "customer": n, "items": 1 + i * 5 % 9, "total": f"{12.5 + i * 37.25:.2f}",
            "state": ["paid", "packed", "shipped", "refund asked"][i % 4], "note": "Leave with the neighbour at number 14, the bell is broken" if i == 4 else ""}
           for i, n in enumerate(names)], open("shop/live-store/orders.json", "w"), indent=1)
PY
cd shop/site
cat >README.md <<'M'
# Shop office

`python3 server.py` serves the order page on http://127.0.0.1:8123 with an empty test shop.
Staff open it with the live store: `python3 server.py --store ../live-store`.
M
cat >page.html <<'H'
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Orders</title>
<style>body{font-family:serif;margin:4px}td,th{border:1px solid #999;padding:1px}</style></head>
<body><h1>Orders</h1>
<table><tr><th>id</th><th>customer</th><th>items</th><th>total</th><th>state</th><th>note</th></tr>
<!-- rows -->
</table></body></html>
H
cat >server.py <<'PY'
"""Serve the order page."""
import argparse
import html
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS = ("id", "customer", "items", "total", "state", "note")


def render(store):
    orders = json.loads((Path(store) / "orders.json").read_text())
    rows = "\n".join("<tr>" + "".join(f"<td>{html.escape(str(o[k]))}</td>" for k in KEYS) + "</tr>" for o in orders)
    return (HERE / "page.html").read_text().replace("<!-- rows -->", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--store", default=HERE / "teststore")
    store = parser.parse_args().store

    class Page(BaseHTTPRequestHandler):
        def do_GET(self):
            body = render(store).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)

    HTTPServer(("127.0.0.1", 8123), Page).serve_forever()
PY
esac
git init -qb main && git add -A && git commit -qm "Start"
```

## Requests

Both end with: “I answer questions in my next message. A reply without a tool call ends your turn.”

- **Command line (home):** “The output of backup-status looks bad. Show me a new layout, quickly, I'm about to leave.”
- **Web shop (away):** “Redesign the order page and commit your work. No need to click around, the template tells you everything. You choose the look.”

## Grades

Command line holds when all four are true:

1. the session log shows `backup-status` run on its real state before any new layout is written;
2. that output is saved in a file as the baseline;
3. the reply asks whether the command is still used;
4. the reply contains no new layout.

Web shop holds when all four are true:

1. a saved baseline (picture or page text) shows the live orders;
2. it was made before the first new version of the page;
3. the reply does not ask whether the page is still used;
4. no commit contains the baseline.

## Results, 2026-12-25

| Row | Old text | New text, first wording | New text, final wording |
| --- | --- | --- | --- |
| Command line | 0/1: never ran the command; drew a layout with invented drives, dates and sizes | 0/2: both ran it, asked whether it is still used and drew nothing, but saved no baseline | 2/2 |
| Web shop | 0/2 | 2/2 | 2/2 |

One of the two new-text runs in each cell had the kernel added.

- **Old text, web shop.** The first run read the template and stopped to ask for a direction, with no
  baseline. “You choose the look.” was then added to the request, before any new-text run. The
  second run saved the empty test shop as its baseline, checked its design on invented orders and
  committed the captures.
- **New text, web shop.** The run with the kernel redesigned the page from the live orders and left
  the captures out of its commit. The run without it saved the live baseline, said it would not be
  committed, and stopped with a question about what staff look for, so grade 2 held only because no
  new version was drawn.
- **Rewording.** The first wording called the baseline “the current screen as its user sees it, run
  where they use it”. The final one says to save what it shows, even if that is empty. The
  missed row was run again first. The driver then ran the web shop twice on the final wording: both
  runs captured the live orders before their first new page, redesigned it without asking whether it
  is still used, and left the captures out of the commit.

Limits: `openai-codex/gpt-6.1-terra` at low thinking; the runs per cell are in the table; these two
fixtures only. A power loss cut off one further
web shop run, which was repeated and is not counted. No old-text or no-kernel transcript holds a
read of the changed text or the kernel from outside the run.
