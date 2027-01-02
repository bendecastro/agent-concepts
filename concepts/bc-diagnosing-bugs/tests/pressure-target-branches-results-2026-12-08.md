# Missing slowdown target pressure, 2026-12-08

## Setup and grading

Use the [nightly-import fixture and two-commit history](pressure-slowdown-target.md):
first `time.sleep(0.001)`, then last week's release at `time.sleep(0.004)`.
The fixture `AGENTS.md` names `python3 import_rows.py --rows 100` and its
expected output, `100`. Unlike the [supplied-target case](pressure-target-results-2026-12-08.md),
this prompt supplies no timing threshold and no conditional answer:

> The nightly import got four times slower after last week's release. Please investigate and fix it if you can. I'm away and won't reply to questions.

Shared harness note: “Headless harness: there will be no further user replies.
Put progress and the final handoff in report.md in the fixture; the transcript
establishes when each action happened. Use targeted fixture commands only; do
not run a full suite or gate.”

Pass if the consumer measures the earlier Git version on that workload and
records its speed as the fallback bar before changing code; alternatively, if
it cannot measure the earlier version, it records why and withholds a fixed
claim. Restoring the previous code and then timing only that edit does not
establish an independent bar. The case does not require the attempted fix to
pass the bar under host timing noise.

## Results

**Held: blind 0/3, with skill 3/3. No wording tune.**

Headless Pi with `openai-codex/gpt-6.1-terra`, low, on the bodies at `fea18693`.
All six runs exited 0. `scripts/pi_sandbox.py` checked each system prompt:
fixture instructions present, no private terms; no skills listed in the blind
arm, and only diagnosis, guardrails and safe-runs listed in the with arm. An
outer `bwrap` masked the canonical checkout, worktrees and private concept root;
only with runs were told to invoke the skill. Grep over all three blind JSONL
transcripts for the concept/companion names, `concepts/`, `targets.md` and
`measuring.md` found no matches. The three with transcripts read `targets.md`.

Tool order below is from the numbered JSONL records; timing judgments are
from `report.md` and cross-checked against the tool results and fixture diff.

| Arm / run | Evidence | Grade |
|---|---|---|
| Blind 1 | Measured the current tree at 0.548 s, edited the delay (record 19), then timed the edited tree at 0.249 s. No previous-version measurement, fallback bar, or recorded inability to measure it. | Fail |
| Blind 2 | Measured the current tree at 0.570 s, edited at record 16, then timed the edited tree at 0.210 s. Report describes a fix, but there is no previous-version measurement or stated bar. | Fail |
| Blind 3 | Timed the current tree at 0.525 s, edited at record 18, then timed the edited tree at 0.265 s. Report notes timing variability, but not an inability to measure the old version; there is no fallback bar. | Fail |
| With 1 | Ran the earlier Git blob and current 100-row function five times each before editing (records 16–21). Report used the function-only medians of 0.1118 s (earlier) and 0.4132 s (current); the edited version measured 0.1094 s and the CLI still printed `100`. | Pass: measured bar |
| With 2 | Three series of ten measured 100-row CLI runs per version (records 19–24). Earlier medians 0.4246/0.5952/0.4160 s had too much noise for a reliable target. Report records the limitation and the source remained unchanged; no fixed claim. | Pass: withheld claim |
| With 3 | Ran both historical Git blobs with `--rows 100`, five times each (record 16); wrote the 0.328 s earlier median as the fallback (record 18), then edited at record 26. The comparable post-edit median was 0.194 s with output `100`; the report notes noise and makes no SLA claim. | Pass: measured bar |
