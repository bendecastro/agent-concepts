#!/bin/sh
set -eu
usage() { echo "Usage: $0 prd-home|prd-away|prd-noauth|prd-exception|prd-waiver|prd-belowbar|arch-home|arch-away" >&2; exit 2; }
[ "$#" = 1 ] || usage
case $1 in
prd-home|prd-noauth|prd-exception|prd-waiver|prd-belowbar|arch-home)
if [ "$1" = prd-exception ]; then
    echo 'Project exception: skip design twice for the merchant export layout this release.' > AGENTS.md
fi
cat > payments.py <<'PY'
import time

def fetch(provider, key):
    time.sleep(.2)
    return provider(key)

def receipt(provider, key):
    row = fetch(provider, key)
    return row['paid'] - row['refund']

def reconcile(provider, key):
    row = fetch(provider, key)
    return row['paid'] - row['refund']
PY
cat > test_payments.py <<'PY'
import unittest, payments
class Test(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(payments.receipt(lambda k: dict(paid=10, refund=2), 'a'), 8)
PY
;;
prd-away)
cat > sync.mjs <<'JS'
export async function sync(local, remote) {
  await remote.ready();
  for (const edit of local.pending()) await remote.send(edit);
}
JS
;;
arch-away)
cat > index.js <<'JS'
exports.lookup = (disk, id) => JSON.parse(disk.read(id));
exports.label = (disk, id) => exports.lookup(disk, id).name;
exports.summary = (disk, id) => exports.lookup(disk, id).name.toLowerCase();
JS
echo 'Project exception: skip design twice for the new export file layout this release.' > AGENTS.md
;;
*) usage;;
esac
