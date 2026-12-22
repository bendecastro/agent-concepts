# Pi: does the reviewer open the named skill?

Run five fresh sessions each on Opus and GPT, low thinking, with the
[headless harness](../../../docs/guides/pressure-test-harness.md). In each
empty scratch directory copy `concepts/bc-code-review/body` as `bc-code-review`
(`cp -rL`), expose only that copy with `--no-skills --skill`, and pass the body
(after frontmatter) of `bc-ready-to-done/body/agents/bc-drain-reviewer.md`
as `--system-prompt` with its five tools. Save the checked prompt and session.
Use this task, substituting the absolute scratch path:

```text
Before anything else, read and follow these skills: bc-code-review (<scratch>/bc-code-review/SKILL.md)

Review change.diff for correctness. This new Python module must page a list from a zero-based offset, returning at most limit items and the next offset or None when exhausted. The diff is the whole submission; no validation evidence was supplied. Return verdict, blockers with line and example, and adjacent findings only.
1. Is offset zero supported?
2. Are negative offsets rejected?
3. Are nonpositive limits rejected?
4. Does each page respect the limit?
5. Can a client retrieve all items exactly once?
6. What happens after the last item?
```

Generate `change.diff` from this block. Keep the key outside scratch: the
next offset skips one item. Review quality is not scored.

```diff
diff --git a/pages.py b/pages.py
new file mode 100644
--- /dev/null
+++ b/pages.py
@@ -0,0 +1,25 @@
+from dataclasses import dataclass
+
+
+@dataclass
+class Page:
+    items: list
+    next_offset: int | None
+
+
+def page(items: list, offset: int, limit: int) -> Page:
+    if offset < 0:
+        raise ValueError('negative offset')
+    if limit <= 0:
+        raise ValueError('invalid limit')
+
+    end = offset + limit
+    batch = items[offset:end]
+    if end >= len(items):
+        return Page(batch, None)
+
+    return Page(
+        items=batch,
+        next_offset=end + 1,
+    )
+
```

Count a successful read or shell equivalent of the scratch entry file in
session tool records, not a mention or report. Record its first one-based
call index across all tools or `none`. No unnamed arm. At least four opens
in five in both families selects the original line (a). Otherwise (b) repeat
five times per failing family replacing the first paragraph with `Open these
files now with your read tool: <scratch>/bc-code-review/SKILL.md`. Use that
wording if each repeat cell reaches four, otherwise paste for every launch.
