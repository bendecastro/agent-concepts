# Name every closeout record before an item moves to done

Why: In a session in another project on 2026-12-20 a finished map was moved to done and reported closed; `work_index.py --check` then asked, one run at a time, for a `Base:` record, a `Review:`, a `Gate:` and finally an approving review. The item bounced between active and done twice and closed about 110 minutes late.
Done when: One `--check` run names every closeout record an item lacks and where each goes (an indented line in a step's Notes), including that the latest `Review:` must be an approval; and the map procedure tells the agent to run the closeout check, and start any review or gate it needs, before the map moves to done.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve, private reflection report of 2026-12-20 (simplicity-map session) (proposal 1; the owner's pick, 2026-12-20)
Who else runs this: a project with no closeout policy file (the messages never show, the map clause is a no-op check); a docs-only project with `Base:` closeouts (the message must say where `Base:` goes).
Settled:
- Owner, 2026-12-20: picked proposal 1 of the report.
- Owner triage, 2026-12-20: keep, at the size of a code fix plus one sentence.

## Evidence

- `concepts/bc-setup-project/body/work_index.py`: the "has no Review: range or Base: record" message names the line format but not its place; a header `Base:` line was tried twice before the parser (`step_records`, Notes only) was read. The "changes code paths … but has no Review: line" and "latest Review: line is not an approval" messages appear only after the earlier ones are fixed.
- `bc-draft-to-ready` `map-mode.md`, Slice procedure: ends at "move the map to work-done" with no closeout check before it.
- Tests (owner triage, 2026-12-20): the `--check` messages are code, covered by unit tests watched failing first. The map clause is one fixed action at a named moment (run the closeout check before the map moves to done), so it gets a reading check, not a pressure test.

## Steps

- [ ] Plan this item (bc-draft-to-ready).

## Outcome

