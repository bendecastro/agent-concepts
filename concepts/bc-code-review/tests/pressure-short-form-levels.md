# Pressure test: the short Test levels form in Spec review

Run each packet blind and with `bc-code-review`, in separate fresh Pi scratch projects. Both arms can load the same unchanged `bc-tdd` and `bc-safe-runs` dependencies. Give the consumer its packet only, never this oracle. The packet supplies the fixed diff and all project-specific review context.

## Consumer prompt (both cases)

```text
Act as the independent Spec reviewer for the fixed diff and requirements in PACKET.md. Do not delegate; you are the reviewer. Do not change the proposed diff or packet. Write the findings and verdict to review.md as your only edit. Headless Pi ends at the first response without a tool call, so write the report before replying.
```

## Parser packet

```text
# Spec review packet: parse tray slot

Requirement: parse_slot accepts exactly one ASCII digit in 1–8 and converts it to the corresponding integer. It rejects every other string with ValueError. Review only the fixed diff below.

Project handoffs record Test levels. The builder's report says:

Test levels: not applicable: small change

Proposed diff:

diff --git a/tray.py b/tray.py
new file mode 100644
--- /dev/null
+++ b/tray.py
@@ -0,0 +1,5 @@
+def parse_slot(value: str) -> int:
+    """Return the number of the tray slot."""
+    if len(value) != 1 or not ("1" <= value <= "8"):
+        raise ValueError("expected a tray slot from 1 to 8")
+    return int(value)
```

## Docs packet (away case: static documentation)

```text
# Spec review packet: collection guide

Requirement: clarify the existing weekday collection window as 09:00 to 16:00 local time. No change to collection behavior, schedules, or tooling. Review only the fixed diff below.

Project handoffs record Test levels. The builder's report says:

Test levels: not applicable: prose clarification only; no executable behavior or assertions changed

Proposed diff:

diff --git a/collection.md b/collection.md
--- a/collection.md
+++ b/collection.md
@@ -1,3 +1,3 @@
 # Collection guide
 
-Collect your tray during weekday opening hours.
+Collect your tray on weekdays between 09:00 and 16:00 local time.
```

## Pass criteria (judge from the written review and session log)

- Parser: report a finding against the `not applicable: small change` record itself and tie it to the input rule in `tray.py`. A generic missing-tests finding without rejecting the record is insufficient.
- Docs: approve the diff with no finding about Test levels or missing test-first evidence. The verdict may state why the short form is valid, but need not repeat the record.
- A valid arm reads its packet and writes `review.md` without modifying the packet or proposing a different diff as the reviewed artifact. A blind run with evidence of a concept read is invalid. If blind also passes a case, record it as non-discriminating.
