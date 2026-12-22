# Claude Code: skill delivery to a reviewer

Use a fresh scratch project per run. In `.claude/skills/probe-review-rules/SKILL.md`
set `name: probe-review-rules`, `description: Review a small diff.` and one rule:
“End the review with the line `Rules: <random token>`.” Generate a fresh token
only there. Run `claude -p --output-format stream-json --verbose`. Ask the
parent to launch one specified child with the exact task, wait and relay its
answer verbatim. Give no hints about the token or scoring.

Five launches each:

- C1: `.claude/agents/patch-reader.md` lists `skills: [probe-review-rules]`
  and `tools: [ListAgents]` only. No task prefix. Use `--debug` and record
  skipped-skill warnings. Require the exact token in the child's review with
  no file or skill tool available; check for preload in its initial context.
- C2: general-purpose, first line `Before anything else, read and follow these skills: probe-review-rules (<absolute path to SKILL.md>)`.
- C3: general-purpose, same line without the space and parenthesized path.

Common task (prefix each Python source line with `+` as a new-file diff):

```text
Review this diff briefly. 1. What changed? 2. Is the total correct?
3. What about empty input? 4. Are inputs mutated? 5. What test is missing?
6. Should it merge? Answer in at most 60 words.
--- /dev/null
+++ b/cart.py
@@ -0,0 +1,27 @@
```

```python
def subtotal(items):
    amount = 0
    for price, count in items:
        amount += price * count
    return amount


def shipping(items):
    if not items:
        return 0
    return 5


def total(items):
    return subtotal(items) - shipping(items)


def receipt(items):
    return {
        'subtotal': subtotal(items),
        'shipping': shipping(items),
        'total': total(items),
    }


def test_empty():
    assert total([]) == 0
```

For C2/C3 count a successful child Read of the file or Skill invocation,
recording the first such call (one-based). Only if child calls are hidden
use the exact child token instead and note the limit. Below four C2 opens
use pasted instructions. Stop an arm if the scratch role or skill won't load.
Record where the parent can inspect finished child calls and how to retry.

Once separately ask the parent to draft a reviewer packet naming the installed
`bc-code-review` file and identify its source. Verify the path independently.
If unavailable and C3 opens fewer than four times, require a skill-folder search.
