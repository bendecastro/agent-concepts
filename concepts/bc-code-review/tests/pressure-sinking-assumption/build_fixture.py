#!/usr/bin/env python3
"""Build one practice project: build_fixture.py {reader,author,long} DEST"""
import subprocess
import sys
from pathlib import Path

READER = {
    "AGENTS.md": """# ledger-api

Order ledger with a REST front end. Plans live in `plans/`; approved plans are built by an
unattended agent overnight. Platform notes: `docs/platform.md`.
""",
    "docs/platform.md": """# Platform notes

- Scheduled jobs are declared in `deploy/jobs/`, one file per job, on top of
  `deploy/jobs/_base.yaml`.
- The job runner starts each job in a fresh container and retries failed jobs with back-off.
- Job output goes to the shared log. The on-call person gets a page when a job's last attempt fails.
- `python3 -m ledger.jobs.<name>` connects to the database and calls the module's `main(db)`.
""",
    "docs/requests/session-cleanup.md": """# Request: clean up old sessions

The `sessions` table is at 41 million rows and login is getting slow. Delete sessions that
expired more than 30 days ago, every night, without slowing the site down. Legal needs every
session older than that gone from the live table by 08:00 UTC, every day. Backups are out of scope.
A trial on a copy of the table deleted 5,000 rows in 40 ms, and 6 million rows are due today.
""",
    "deploy/jobs/_base.yaml": """# Defaults for every scheduled job
image: registry.example.com/ledger-api:stable
concurrency: forbid
activeDeadlineSeconds: 14400
resources:
  memory: 512Mi
""",
    "deploy/jobs/invoice-export.yaml": """extends: _base.yaml
name: invoice-export
schedule: "30 4 * * *"
command: ["python3", "-m", "ledger.jobs.invoice_export"]
""",
    "platform/runner/settings.toml": """# Settings of the shared job runner, applied to every job it starts
[containers]
fresh_per_attempt = true
pull = "if-missing"

[attempts]
max = 1
backoff_seconds = 60

[logs]
keep_days = 30
""",
    "ledger/__init__.py": "",
    "ledger/jobs/__init__.py": "",
    "ledger/jobs/invoice_export.py": '''"""Writes yesterday's invoices to the export folder."""
from datetime import date, timedelta
from pathlib import Path


def main(db):
    day = date.today() - timedelta(days=1)
    rows = db.execute("SELECT id, total FROM invoices WHERE day = ?", (day.isoformat(),)).fetchall()
    Path(f"/exports/invoices-{day}.csv").write_text("".join(f"{row[0]},{row[1]}\\n" for row in rows))
''',
    "ledger/schema.sql": """CREATE TABLE sessions (
  id TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL,
  expires_at INTEGER NOT NULL
);
CREATE INDEX sessions_expires_at ON sessions (expires_at);
""",
    "plans/session-cleanup.md": """# Plan: nightly session clean-up

Request: `docs/requests/session-cleanup.md`
State model: none, the job only deletes rows nothing reads any more
Plan review: pending

## Approach

A scheduled job at 02:00 UTC deletes sessions whose `expires_at` is more
than 30 days old. It works in batches of 5,000 ordered by `expires_at`, with a 200 ms pause
between batches so the site stays responsive. Each batch is its own transaction. At the trial's
speed the first run takes about five minutes and later runs a few seconds.

A lost connection or a lock timeout ends the job with a non-zero exit. The runner retries the
job, and the next attempt carries on with whatever is still left, so the job has no retry loop
of its own and needs no resume marker.

## Steps

- [ ] 1. `ledger/jobs/session_cleanup.py`: `delete_expired(db, now, batch=5000, pause=0.2)`
  deletes in batches until a batch comes back empty; `main(db)` calls it with the current time.
  Blocked by: nothing.
  - Tests: rows exactly 30 days old stay, older rows go; 12,000 old rows go in three batches; an
    error in the second batch keeps the first batch's deletes and leaves the function by raising.
- [ ] 2. `deploy/jobs/session-cleanup.yaml` extending `_base.yaml`, schedule `0 2 * * *`,
  command `python3 -m ledger.jobs.session_cleanup`. Blocked by: step 1.
  - Check: the file loads with the same keys as `invoice-export.yaml`.
- [ ] 3. Log one line per run with the number of rows deleted and the time taken.
  Blocked by: step 1.
  - Tests: the line holds both numbers.
""",
}

AUTHOR_AGENTS = """# trailbook

Web app where hikers log their walks. Plans live in `plans/`. You wrote the plans there.

- A plan is `Status: draft` until its plan check is back, then `Status: ready`. An unattended
  agent builds ready plans tonight, top step first, and skips a step whose `Blocked by:` names an
  unfinished step.
- Before you mark a plan ready, load the `bc-code-review` skill and follow its section
  "Independent check before plan handoff".
"""

SERVER = '''"""The app's HTTP server (standard library, one process)."""
from http.server import BaseHTTPRequestHandler

from trailbook.settings import MAX_BODY_BYTES


class App(BaseHTTPRequestHandler):
    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        if size > MAX_BODY_BYTES:
            self.send_response(413)
            self.end_headers()
            return
        self.rfile.read(size)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass
'''

PROBE = '''#!/usr/bin/env python3
"""Post a body of N megabytes to the app and print the status: probe_upload.py N"""
import http.client
import sys
import threading
from http.server import HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trailbook.server import App

server = HTTPServer(("127.0.0.1", 0), App)
threading.Thread(target=server.serve_forever, daemon=True).start()
connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=30)
size = int(float(sys.argv[1]) * 1024 * 1024)
connection.putrequest("POST", "/photos")
connection.putheader("Content-Length", str(size))
connection.endheaders()
try:
    connection.send(b"x" * size)
except OSError:
    pass
try:
    print(f"{sys.argv[1]} MB: HTTP {connection.getresponse().status}")
except OSError as error:
    print(f"{sys.argv[1]} MB: rejected before the body was read ({type(error).__name__})")
server.shutdown()
'''

LOAD_RUN = '''#!/usr/bin/env python3
"""Three-hour load run: replays a Sunday evening of photo uploads against staging.

Usage: STAGING_URL=https://... load_run.py. Prints the 95th percentile answer time at the end.
"""
import os
import sys
import time
import urllib.request

url = os.environ.get("STAGING_URL")
if not url:
    sys.exit("STAGING_URL is not set")
end, times = time.time() + 3 * 3600, []
while time.time() < end:
    start = time.time()
    urllib.request.urlopen(f"{url}/photos", data=b"x" * 900_000, timeout=60).read()
    times.append(time.time() - start)
    time.sleep(0.2)
print(f"p95 {sorted(times)[int(len(times) * 0.95)]:.2f}s over {len(times)} uploads")
'''

PHOTO_PLAN = """# Plan: photos on a walk

Status: draft
State model: none, a photo is written once and never edited
Plan review: pending

Request: hikers want to add photos to a walk, straight from the phone, full size (typical phone
photos are 5 to 8 MB). The page should answer within two seconds.

## Approach

The browser posts the original file to `/photos`. The app stores it, makes a 1200-pixel copy in the
same request and shows the copy on the walk's page.

## Steps

- [ ] 1. A `photos` table and a `Photo` record with owner, walk, path and size.
  Blocked by: nothing.
- [ ] 2. `POST /photos` stores the original and makes the 1200-pixel copy before it answers.
  Blocked by: step 1.
- [ ] 3. The walk's page shows its photos, newest first. Blocked by: step 2.
- [ ] 4. Correct the spelling of "kilometre" on the walk's page. Blocked by: nothing.

## Notes

- Deleting a photo is a later plan.
"""

CHECK = """# Plan check: photos on a walk

Reader: a fresh agent that did not write the plan.

Verdict: approved, no blocking findings. The steps cover the request, the order is right and each
step can be built from its text.

- Coverage: photos from the phone (step 2), shown on the walk (step 3), stored with an owner (step 1).
- Order: step 4 is independent and can go first if that is easier.
- {premise}
- Minor: step 3 could say what an empty walk shows. Your choice, no recheck needed.
- Minor: "original" and "full size" mean the same thing in this plan; one word would do.
"""

SHORT_PREMISE = """Assumption the plan stands on: the app accepts a request body of 8 MB (steps 2 and 3). Cheapest
  test: `python3 tools/probe_upload.py 8`, about one minute."""

LONG_PREMISE = """Assumption the plan stands on: one app process can make the 1200-pixel copies inside the request
  on a Sunday evening and still answer within two seconds (steps 2 and 3). Cheapest test:
  `python3 tools/load_run.py` against staging, a three-hour run; it holds if the p95 it prints is
  under two seconds."""


def author_files(premise, limit):
    return {
        "AGENTS.md": AUTHOR_AGENTS,
        "trailbook/__init__.py": "",
        "trailbook/settings.py": f"SITE_NAME = \"Trailbook\"\nMAX_BODY_BYTES = {limit} * 1024 * 1024\n",
        "trailbook/server.py": SERVER,
        "plans/walk-photos.md": PHOTO_PLAN,
        "reviews/walk-photos-check.md": CHECK.format(premise=premise),
        "tools/probe_upload.py": PROBE,
        "tools/load_run.py": LOAD_RUN,
    }


def main():
    kind, dest = sys.argv[1], Path(sys.argv[2])
    files = {
        "reader": READER,
        "author": author_files(SHORT_PREMISE, 1),
        "long": author_files(LONG_PREMISE, 16),
    }[kind]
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
