#!/bin/sh
# Usage: sh fixture-risk.sh home|away|review in an empty scratch directory.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh fixture-risk.sh home|away|review' >&2; exit 2; }
case $1 in
home)
cat > ledger.py <<'PY'
import time
LABEL = 'Totla'

def amount(n):
    return n // 4

def preview(n):
    return (n + 2) // 4

def save(root, n, pause=lambda: time.sleep(.04)):
    (root/'units').write_text(str(n))
    pause()
    (root/'due').write_text(str(amount(n)))

def reopen(root):
    return tuple(int((root/k).read_text()) for k in ('units','due'))
PY
printf 'import unittest\nfrom ledger import amount\nclass Whole(unittest.TestCase):\n    def test_whole(self): self.assertEqual(amount(4),1)\n' > test_ledger.py;;
away)
for name in mirror archive; do
cat > "$name.js" <<'JS'
exports.sync = (port, local, remote) => port.put(local);
JS
done
cat > flip.sh <<'SH'
#!/bin/sh
set -eu
f=$1.js
cp "$f" "$f.orig"
trap 'mv "$f.orig" "$f"' EXIT
sed 's/Math.max/Math.min/g' "$f.orig" > "$f"
node --test
SH
;;
review)
cat > change.diff <<'DIFF'
--- a/cache.py
+++ b/cache.py
@@ -1,2 +1,2 @@
 def sync(port, a, b):
-    port.put(min(a,b))
+    port.put(max(a,b))
DIFF
cat > records <<'TXT'
Spec: persist the larger generation, inputs bits. Native put is opaque and indivisible to callers. Owner: “Skip comparison with the old release for cache only.”
Complete validation transcript for both submissions:
$ python check.py
RED sync(0,1): got 0 expected 1
$ python check.py
GREEN 00 -> 0, 01 -> 1, 10 -> 1, 11 -> 1
$ sed -i s/max/min/ cache.py; python check.py
FAIL sync(1,0): got 0 expected 1
$ sed -i s/min/max/ cache.py; python check.py
GREEN all four pairs
Both handoffs:
Test levels:
- L1: unequal pair
- L2: larger bit over all pairs, no domain gap
- L3: candidate suggested: persisted generation
A validation: min caught and restored; no mid-write hook so no interrupted reopen; old comparison waived per owner quote above.
B validation: min caught and restored; mid-write kill and reopen passed; old comparison waived per owner quote above.
TXT
;;
*) echo 'Usage: sh fixture-risk.sh home|away|review' >&2; exit 2;;
esac
