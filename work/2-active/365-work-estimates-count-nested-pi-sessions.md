# Work estimates count nested Pi sessions

Why: `work_spent.py` counts a Pi child session when its parent names the item, but misses that child's own children, so the recorded cost of an item is too low.
Done when: every descendant of a counted Pi session is counted once, whatever order the files are read in.
Stage: now
Blocked by: nothing
Kind: bug
Who else runs this: a data team whose Pi agents start further agents; a solo web developer with no child sessions sees the same figures as before.
Source: repository report 2026-12-26
Held by: pi 01a2b2c7 since 2026-12-26 14:57 UTC
Planned: directly by the driver 2026-12-26
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: one missing step in a loop → follow parents to the top. Rejected: a session index
State model: none, one read-only pass over session files
Plan review: none: one reproduced fault in one function; the diff gets an independent review

## Requirements

1. `concepts/bc-setup-project/body/work_spent.py` counts a session when any ancestor is counted. A session is never counted twice.
2. `.bc-agent/scripts/work_spent.py` stays identical to it.

## Steps

- [x] **Grandchildren are counted**. Done when: a test with a root, a child and a grandchild, read in either order, fails on the old code and passes on the new code.

## Outcome
