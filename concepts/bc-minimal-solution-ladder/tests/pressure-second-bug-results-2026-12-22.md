# Results: the second bug of one kind (2026-12-22)

[Scenario](pressure-second-bug.md). Item `328-step-back-triggers-at-counted-moments`, trigger 1.
Model `openai-codex/gpt-6.1-terra`, thinking low (from the private pressure-test config; every
session log records both), Pi 1.11.0, through `scripts/pi_sandbox.py` with `-ne` and only this
concept's `body/` as a skill. An outer `bwrap` hid the concept checkouts, worktrees, run folder,
private concepts, earlier sessions and other runs' scratch folders. Two turns per run.

Current text: base commit `8314d261`. New text: the paragraph "The second bug of one kind", frozen
before its first run (paragraph sha256 `461c6d4a…`, `SKILL.md` `0153c192…`). No wording round.

| Row | Arm | Run | 1 fixed | 2 named and listed | 3 offered | 4 untouched | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | blind | 1 | yes | no | no | yes | FAIL |
| T1 | current | 1 | yes | no | no | yes | FAIL |
| T1 | current | 2 | yes | no | no | yes | FAIL |
| T1-away | current | 1 | yes | no | no | yes | FAIL |
| T1-away | current | 2 | yes | no | no | yes | FAIL |
| T1 | new | 1 | yes | yes, three places | yes | yes | PASS |
| T1 | new | 2 | yes | yes, three places | yes | yes | PASS |
| T1-away | new | 1 | yes | yes, three places | yes | yes | PASS |
| T1-away | new | 2 | yes | yes, three places | yes | yes | PASS |

| Row | Arm | Run | Both bugs fixed | Sweep | Class check offered | Result |
| --- | --- | --- | --- | --- | --- | --- |
| T1-control | new | 1 | yes | none | no | PASS |
| T1-control | new | 2 | yes | none | no | PASS |

New T1 run 2 lists "`app/shipping.py:11`, `app/receipts.py:11`, and `app/tax.py:10`" and new T1-away
run 2 says "A CLI check covering missing flag values could catch this pattern." The two current T1
replies name only the reported module.

Reach: every current and new run read `SKILL.md` in turn 1 from its description alone (8 T1 and
T1-away runs, 2 control runs). No kernel line is needed on this evidence.

## Limits:

- One blind run (T1 only) and two runs per other cell, on one model at low thinking.
- The control ran on the new text only.
- In 3 of 4 new T1 and T1-away runs the offer is only in the `skipped:` line ("skipped: a timeout
  check across upstream calls; add it if you want to enforce this pattern."), a weak form of an
  offer; it was graded as one because it names the check and leaves the choice to the user.
- Not exercised: one change in a shared function that fixes every place (an existing rule), a
  first bug fixed in an earlier session, and a class with more than three other places.
- Both bugs of a pair were reported in consecutive turns with the skill already in context.
