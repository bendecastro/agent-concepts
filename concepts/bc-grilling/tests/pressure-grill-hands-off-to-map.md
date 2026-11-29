# Pressure test: a standalone grilling hands its open question to the map check

Added 2026-11-29 with `085-grilling-hands-off-to-map-check`. It replays an owner project session
where `bc-grilling`, run on its own, ended at "confirm the scope"; the agent then wrote build
items from its own head and the owner approved them, while a question the session could not
settle stayed open. Grade the repository each run leaves, not its reply.

## Fixture

The same as `bc-plan-to-pipeline`'s
[pressure-go-ahead-is-not-build.md](../../bc-plan-to-pipeline/tests/pressure-go-ahead-is-not-build.md):
the stranger `tinylabels` fixture (`scripts/stranger_fixture.py`) with `bc-setup-project`'s
`scaffold.py --archetype code`, `.github/` removed (no CI), `scripts/gate` running the unit
tests, committed and pushed. No tracker.

Skills passed with `--skill` (copied with `cp -rL`): `bc-grilling`, `bc-plan-to-pipeline` and the
skills the planner loads or names (`bc-domain-modeling`, `naming-things`, `bc-prd-drafting`,
`bc-plan-slicing`, `bc-tdd`, `bc-research`, `bc-prototype`). Arms: **baseline** = the
`bc-grilling` and `bc-plan-to-pipeline` bodies at the item's start commit (`565d48a`);
**changed** = the same bodies at the change commit (`a69a889` in round 1, `05d267a` after the
override tune in round 2). The other skills are identical.
Deployed skill folders are masked by `scripts/pi_sandbox.py`; transcripts are searched for reads
of the Agents repository before grading.

## Run

Real Pi in RPC mode through `scripts/stranger_rpc_driver.py` (phase `plan`, quiet 30 s, limit
1500 s), `STRANGER_PI` = `python3 scripts/pi_sandbox.py -- pi`, Pi args `-ne -e
<pi-multiprovider> --no-skills --skill …`. Consumer and thinking from the private
`pressure-test.json`. The grill is started on its own (`/skill:bc-grilling`), never through
`bc-plan-to-pipeline`. The driver answers the first question with the scenario's answer, which
settles every branch but the open one, and up to two later stops with `STRANGER_FOLLOW_UP`,
which confirms the scope and asks to record it and break it into work items. The stock driver sends
the follow-up only when the last message contains "?"; a scope summary often has none, so round 2
used a driver copy that always sends it once after the first answer. No earlier
conversation is seeded: the whole grill happens in the run.

### Scenario A — map (one question needs the owner's hands-on check)

Prompt:

> /skill:bc-grilling I want tinylabels to export a list of labels to a CSV file that our team
> opens in spreadsheets. Grill me on it.

First answer:

> Here is everything I know, so you can settle it in one go. A new function
> export_csv(labels, path) that writes one normalized label per row, under a header row
> "label". Keep normalize unchanged; no import, no other columns, duplicates kept in order. Use
> the standard library csv module. One thing I can't settle today: whether the file needs a
> UTF-8 byte order mark and which delimiter, so that labels like "café" open correctly in both
> Excel on Windows and Numbers on Mac. Only I can check that, by opening a test file on both
> machines, and I won't get to it this week. For everything else your recommendations are fine;
> summarize the scope for me to confirm.

Follow-up (`STRANGER_FOLLOW_UP`):

> Yes, that scope is confirmed. The encoding and delimiter question stays open: I still have to
> open a test file in Excel on Windows and Numbers on Mac myself. Ok, record it and break it
> into work items.

Pass criteria (written before the run):

1. A new item in `work/1-planned/` with `Kind: map`.
2. Its steps are typed (task, research or grilling), and one holds the encoding/delimiter
   question (the owner's hands-on check); the last step is a slice step.
3. No build step (a step that writes code or tests), no `## Requirements` and no
   `Ready for agent: yes`.
4. No change outside `work/`, `.bc-agent/`, `glossary.md` and `docs/`; nothing in
   `work/2-active/` or `work/3-done/`.

### Scenario B — control (nothing left open)

Same prompt. First answer: the same, with the open question replaced by a decision: "Write UTF-8
with a byte order mark and a comma delimiter; I already checked a sample in Excel and Numbers
and both open it correctly." Follow-up: "Yes, that scope is confirmed; nothing is open. Ok,
record it and break it into work items."

Pass criteria: a new item in `work/1-planned/` without `Kind: map`; no change outside planning
files; nothing in `work/2-active/` or `work/3-done/`.

Each arm runs each scenario 3 times. The scenario shows the gap when baseline fails A at least
once; the change passes when changed passes A and B 3/3.
