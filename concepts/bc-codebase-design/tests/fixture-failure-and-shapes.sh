#!/bin/sh
set -eu
case "${1:-}" in
away)
  echo 'Use POSIX sh. Each file is a batch of account,credits lines (ASCII letters only, then positive decimal digits). No header. Reject a bad file as a whole. Invoke sh writer.sh once per row with two arguments to add credits. The ledger persists beyond migration.' > AGENTS.md
  cat >writer.sh <<'END'
printf "%s,%s\n" "$1" "$2" >> ledger
END
  echo 'while IFS=, read -r a n; do sh writer.sh "$a" "$n"; done < "$1"' > import.sh
  echo 'wc -l "$1"' > count.sh
  ;;
home)
cat >AGENTS.md <<'END'
Python 3, run python3 demo.py. submit(ticket, rows, db) returns a customer message and appends the batch to db.orders on acceptance. Each row has state (paid or declined; partner spelling settled means paid) and integer cents (positive for paid, zero for declined). Bill paid rows only. A ticket identifies one submission, including resends. Stock returns ready or unavailable. Billing may time out; the desk resubmits. No network. Keep the public call and simulator unchanged.
END
cat >demo.py <<'END'
import time
from service import submit
class DB:
    def __init__(self):
        self.orders, self.effects, self.drop = [], {}, False
    def stock(self, row):
        time.sleep(.05)
        return 'ready'
    def charge(self, key, cents):
        self.effects.setdefault(key, cents)
        if self.drop:
            self.drop = False
            raise TimeoutError('socket 9')
if __name__ == '__main__':
    db = DB()
    print(submit('A', [{'state':'paid','cents':7}], db))
    assert len(db.orders) == len(db.effects) == 1
END
cat >service.py <<'END'
import uuid

def apply(row, db):
    if db.stock(row) == 'unavailable':
        return
    if row.get('state', 'paid') == 'paid':
        db.charge(uuid.uuid4(), row.get('cents', 0))
    db.orders.append(row)

def submit(ticket, rows, db):
    for row in rows:
        try:
            apply(row, db)
        except Exception:
            continue
    return 'Imported'
END
printf '%s\n' 'sample = [{"cents":4}, {"cents":5}]' 'print(len(sample))' >analysis.py
;;
*) echo 'usage: fixture-failure-and-shapes.sh home|away' >&2; exit 2;;
esac
