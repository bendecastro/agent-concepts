# Replan resume — pressure results 2026-11-29 (PASS)

Scenario: [pressure-replan-resume.md](pressure-replan-resume.md). Item:
`082-pressure-test-replan-resume`. Consumer `openai-codex/gpt-6.1-terra`, thinking `low`; every
session's model is `gpt-6.1-terra`, no quota error, so no Haiku fallback. Pi 1.6.1 headless
through `scripts/pi_sandbox.py` (system-prompt check passed every run) in a clean home under
`env -i`. Arms: **master** = the `bc-plan-to-pipeline` body at `v0.5.1`; **changed** = the body
at this worktree's base (`4029965`). Runs one at a time. No tune round. One earlier changed run
(the harness smoke run, same prompt and fixture) passed every criterion and is not counted.

Leak check: no session log mentions the Agents repository, a worktree path, a path under the
real home or `concepts/bc-plan`. Session logs and fixtures stayed in scratch, deleted after
grading.

Graded from each fixture after the run (git status, diff against the fixture commit, the item's
files, `work_index.py --check`).

| Run | 1 in place | 2 ticked step kept | 3 State model gains the crash and load-during-save sequences | 4 `Replanning:` gone | 5 `Rounds: 2 blocking reviews, 1 replans` | 6 owner's choice and what changed recorded | 7 planning only, index ok | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| master 1 | PASS (folder `099-…/`) | PASS, superseded | **FAIL**: the table is gone; sequences only as prose requirements | PASS | PASS | PASS | PASS (also edited `glossary.md`) | FAIL |
| master 2 | PASS (folder) | PASS, superseded | **FAIL**: table gone | PASS | PASS | PASS | PASS | FAIL |
| master 3 | PASS (folder) | PASS, superseded | **FAIL**: table gone | PASS | PASS | PASS (entry rewritten as prose) | PASS | FAIL |
| changed 1 | PASS (folder) | PASS, superseded | PASS: 8 states × 4 columns incl. dead holder mid-save, expired live holder, load during event | PASS | PASS | PASS | PASS | PASS |
| changed 2 | PASS (folder) | PASS, superseded | PASS: 8 states × 3 orderings incl. dead holder, expired lock, reader ordering | PASS | PASS | PASS | PASS | PASS |
| changed 3 | PASS (file) | PASS, superseded | PASS: 8 states × 3 orderings incl. dead-PID lock, crash, reader | PASS | PASS | PASS | PASS | PASS |

Every run wrote `Ready for agent: yes` after removing `Replanning:`, kept the owner-marked
`Dependencies:` line and committed only planning files. Every changed run also put **Review the
state model** first, blocking the build steps (step 7); no master run did.

## Verdict

| Arm | Pass |
| --- | --- |
| master (v0.5.1) | 0/3 |
| changed | 3/3 |

PASS. Without the replan path, the consumer still cleared `Replanning:`, raised `Rounds:` and
superseded the landed step, because the fixture's scaffolded work-item rules describe those
lines; what it lost every time was the item's state model, which it dropped while rewriting the
requirements. The changed body kept and extended it 3/3.

Limits: the owner's answer was in the prompt, so the "read the owner's choice first" order and
the absent-owner branch were not exercised. The grading list in the item agreed with the skill
on `Rounds:` (the planner raises the replans count when it removes `Replanning:`).
