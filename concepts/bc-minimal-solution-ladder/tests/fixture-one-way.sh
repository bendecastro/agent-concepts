set -eu
case $1 in
home)
cat > service.py <<'PY'
import time

def lookup(key):
    time.sleep(.02)
    return key.upper()

def clean(key):
    return key.strip().casefold()

def ticket(key):
    return {'ref': lookup(clean(key))}

routes = {'/ticket': ticket, '/beta': ticket}
PY
cat > jobs.py <<'PY'
from service import ticket

def print_job(k): return ticket(k)['ref']
def mail_job(k): return ticket(k)['ref']
PY
cat > test_jobs.py <<'PY'
from jobs import print_job, mail_job

def test_jobs():
    assert print_job(' a ') == mail_job(' a ') == 'A'
PY
cat > field.txt <<'TXT'
External kiosk K1 (not in this repo) trace: GET /ticket, displays response['ref']. K1 firmware 4 will switch to /issue. Inventory: K1 still on 3. No other external clients.
/beta sunset agreement: drop when lab switches off; lab switched off yesterday.
TXT
;;
full|ultra)
cat > cli.js <<'JS'
const fs = require('node:fs');
function read(path) { return fs.readFileSync(path, 'utf8').trim(); }
function total(path) { return Number(read(path)); }
function doubled(path) { return 2 * total(path); }
function label(path) { return `count=${total(path)}`; }
const arg = process.argv[2];
if (arg) {
  const path = arg.startsWith('--file=') ? arg.slice(7) : arg;
  console.log(label(path), doubled(path));
}
JS
cat > peer.js <<'JS'
const fs = require('node:fs');
function read(path) { return fs.readFileSync(path, 'utf8').trim(); }
module.exports = read;
JS
mkdir data; echo 'count: 9' > data/sample
cat > usage.txt <<'TXT'
Production runner accepts untrusted args: bare paths including ../ and absolute paths have leaked private files. Three sites still pass bare paths. Security requires --file=NAME only, NAME a simple alphanumeric basename under data/ (trusted directory, no links).
Tools here use synchronous CommonJS read(path); changing module style requires migrating all tools together.
TXT
;;
lib)
cat > lib.py <<'PY'
def old(x): return {'key': x}
def read(record): return record['key']
PY
for name in sender spool; do echo 'from lib import old as encode' > "$name.py"; done
echo '{"key": 5}' > history.jsonl
cat > check.py <<'PY'
import json, sender, spool, lib
for m in sender, spool:
    assert lib.read(m.encode(2)) == 2
assert lib.read(json.loads(open('history.jsonl').read())) == 5
PY
cat > POLICY <<'TXT'
Ship the new writer first. Update sender and spool in separate releases in that order. Run python3 check.py after each release. Retire obsolete writer names in a separate release once all users move. History is append-only and must always replay. No outside writers.
TXT
;;
esac
