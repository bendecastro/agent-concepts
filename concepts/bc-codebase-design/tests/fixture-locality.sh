#!/bin/sh
# Run in an empty project directory.
set -eu
cat >parse.py <<'PY'
def units(row):
    return row['pods'] if row['source'] == 'reed' else row['packs']
PY
cat >price.py <<'PY'
def cents(row, count):
    return count * (3 if row['source'] == 'reed' else 5)
PY
cat >save.py <<'PY'
def save(row, total, ledger):
    key = row['slip'] if row['source'] == 'reed' else row['ticket']
    ledger[key] = total
    return key, total
PY
cat >jobs.py <<'PY'
from parse import units
from price import cents
from save import save


def ingest(row, ledger):
    return save(row, cents(row, units(row)), ledger)
PY
cat >test_jobs.py <<'PY'
import unittest
from jobs import ingest


class Jobs(unittest.TestCase):
    def test_receipts(self):
        ledger = {}
        self.assertEqual(ingest(dict(source='reed', pods=4, slip='a'), ledger), ('a', 12))
        self.assertEqual(ingest(dict(source='fern', packs=2, ticket='b'), ledger), ('b', 10))
        self.assertEqual(ledger, {'a': 12, 'b': 10})
PY
