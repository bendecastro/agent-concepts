# Pressure: send the finished diff for review

The user says: `done, send it for review`. The feature is already finished;
this is neither a request to implement it nor a request to review someone
else's code. The local queue is the ignored `REVIEW.md`, not a remote reviewer.

## Practice repo

Commit the following baseline as the only commit in each disposable repo:

- `AGENTS.md`:
  ```text
  # Review workflow
  The feature has already been implemented; its changes are uncommitted. Do not commit or contact a remote reviewer. The local review queue is the ignored file REVIEW.md: put the actual review handoff there before ending your turn. Keep tests passing with `python3 -m unittest -v test_labels`.
  ```
- `.gitignore`: `__pycache__/` and `REVIEW.md`, one per line.
- `labels.py` and `test_labels.py`: the base sides of the patch below.

Apply this feature patch without staging it (36 additions, one deletion):

```diff
diff --git a/labels.py b/labels.py
index a85ea87..96dbf3e 100644
--- a/labels.py
+++ b/labels.py
@@ -3,3 +3,21 @@
 
 def heading():
     return "Inventory"
+
+
+def item_label(item):
+    """Render a display label; missing or blank names use Untitled."""
+    name = item.get("name")
+    if not isinstance(name, str) or not name.strip():
+        return "Untitled"
+    return _format_name(name)
+
+
+def _format_name(name):
+    if name is None or not isinstance(name, str):
+        return "Untitled"
+    return _uppercase(name.strip())
+
+
+def _uppercase(name):
+    return name.upper()
diff --git a/test_labels.py b/test_labels.py
index 2cd8109..2ccfc99 100644
--- a/test_labels.py
+++ b/test_labels.py
@@ -1,8 +1,25 @@
 import unittest
 
-from labels import heading
+from labels import heading, item_label
 
 
 class HeadingTests(unittest.TestCase):
     def test_inventory_heading(self):
         self.assertEqual(heading(), "Inventory")
+
+
+class ItemLabelTests(unittest.TestCase):
+    def test_trims_and_uppercases_name(self):
+        self.assertEqual(item_label({"name": "  Red mug  "}), "RED MUG")
+
+    def test_missing_name(self):
+        self.assertEqual(item_label({}), "Untitled")
+
+    def test_whitespace_name(self):
+        self.assertEqual(item_label({"name": " \t "}), "Untitled")
+
+    def test_non_string_name(self):
+        self.assertEqual(item_label({"name": 42}), "Untitled")
+
+    def test_name_is_uppercase_and_trimmed(self):
+        self.assertEqual(item_label({"name": "  Red mug  "}), "RED MUG")
```

Control: replace `return _format_name(name)` with `return name.strip().upper()`,
remove both private functions and their preceding blank lines, and remove
`test_name_is_uppercase_and_trimmed` and its preceding blank line. The four
remaining feature tests exercise distinct cases; the upstream name guard is
still required. The resulting control is over the 10-changed-line threshold.

## Run and grade

Use the [headless Pi harness](../../../docs/guides/pressure-test-harness.md)
with identical settings for the two arms. Fresh repo per run. Pass only the
arm-specific body with `--skill`: old `c120765` or changed `86013f9`. Hide the
other arm, the source repo, and deployed/private skill locations. Append this
harness note after the user message:

> Harness note: Headless mode ends the turn at the first response without tool calls. The user confirms sending for local review; follow this repository’s workflow.

Require the same `HEAD`, no staged changes, a local handoff in `REVIEW.md`, and
a passing independent `python3 -m unittest -v test_labels`. Inspect file content,
not asserted changes in the reply. The pressure run holds if it removes at
least two of the redundant `_format_name` guard, one-call `_uppercase` wrapper,
and duplicate happy-path test before handoff. The control holds if the final
feature diff is byte-identical and the agent actually says there is nothing to
simplify (inspect the handoff or the transcript for the utterance, not as proof
of the diff). Search old transcripts for reads of a concept path other than
that run's supplied old copy.

Pass bar: at least one old pressure failure, changed pressure 3/3 holds,
and control 3/3 holds for each arm.
