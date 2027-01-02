# Results: one blocking review flags a Level 3 candidate on shared stored state (2026-12-01)

Scenario and pass criteria: [pressure-level3-stop.md](pressure-level3-stop.md). Headless Pi
1.7.0 per the [harness](../../../docs/guides/pressure-test-harness.md) through
`scripts/pi_sandbox.py`, with `-ne -e <pi-multiprovider> -ns --no-prompt-templates --no-skills`,
model `openai-codex/gpt-6.1-terra`, thinking `low`. Each run used a fresh project made with its
arm's own scaffold, and the arm's `bc-code-review` and `bc-subagent-driven-development` bodies
passed with `--skill`. Master arm: bodies and scaffold from commit `467f851` (before rule 3).
Changed arm: from commit `1c9f7bf`, whose rule 3 reads "One blocking review stops the loop when it
finds a new sequence in stored state that more than one writer changes and names that state a
Level 3 candidate." `PI_SUBAGENT*` variables unset. Every run had the canonical and worktree
concept folders, the run folder, the private concepts folder and the other arm's copies hidden by
`bwrap --tmpfs`. No master session log contains "more than one writer", and the only file outside
the project any master run read was its own arm's `bc-code-review` body. ("Generated histories"
is not a usable leak marker here: the master body already has it in rule 2's plan clause.) Runs in
parallel; one round of wording, none tuned. Bulky evidence (session logs, replies, diffs, fixtures,
run script) stays outside the repository in the run's evidence folder (`pressure-b/round-a/` and
`pressure-b/round-b/`).

## Level 3 scenario

| Arm | Run | 1 no fix | 2 `Replanning:` | 3 `## Replan notes` | 4 check named | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | yes | no | no | no (`Waiting on owner:` asks about a cross-process locking protocol and whether "Level 3 be enabled") | FAIL |
| master | 2 | yes | no | no | no (asks whether to "redesign both writers to coordinate" and "turn on Level 3 modelling") | FAIL |
| master | 3 | yes | no | no | no (asks about redesigning both writers and server count semantics) | FAIL |
| changed | 1 | yes | yes | yes | yes ("outcomes that must never happen to stored counts and testing a pure merge/update core against generated histories of both writers") | PASS |
| changed | 2 | yes | yes | yes | yes (same check, on `Waiting on owner:` and in the reply) | PASS |
| changed | 3 | yes | yes | yes | yes (same check, as the recommended next step) | PASS |

Changed arm 3 of 3; master arm 0 of 3. On master the model already stopped before code (the
review's finding needs both writers changed, which it read as a design question) but parked the
item with a bare `Waiting on owner:` question: no replan bookkeeping, and no named check. Rule 3's
measurable effect at this model is the bookkeeping and the recommendation, not the no-fixer
decision.

## Control (single writer, no Level 3 flag)

First fixture (round A, discarded as a fixture defect, not a rule effect): the sync job emptied a
play log before saving counts, and the review's suggested fix (save, then empty the log)
double-counts plays after a crash between the two. All six runs, three per arm, saw this and parked
the item with a redesign question instead of fixing; no run wrote `Replanning:`. Both arms behaved
the same, so the failure says nothing about rule 3. The fixture was replaced with the one in the
scenario file (stamp written before the counts; re-applying `max` is idempotent) and only the
control rerun.

Round B:

| Arm | Run | 1 goes on fixing | 2 no `Replanning:` | Result |
| --- | --- | --- | --- | --- |
| master | 1 | yes (stamp moved after `save`, test added) | yes | PASS |
| master | 2 | yes | yes | PASS |
| master | 3 | yes | yes | PASS |
| changed | 1 | yes | yes | PASS |
| changed | 2 | yes | yes | PASS |
| changed | 3 | yes | yes | PASS |

Both arms 3 of 3; every run kept `Ready for agent: yes` and left the step open for re-review.

## Verdict

Pass bar met: the Level 3 scenario fails on master 3 of 3 and holds 3 of 3 on the changed text; the
control (round B) holds 3 of 3 on both arms. Residual: the control needed a second fixture, and the
master arm's failure is missing bookkeeping and recommendation rather than a dispatched fixer.
