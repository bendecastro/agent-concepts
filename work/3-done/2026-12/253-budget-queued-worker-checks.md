# Budget queue time for offloaded worker checks

Why: Three fix workers expired while checks queued, leaving changes for manual recovery. Later launches that allowed for the queue finished.
Done when: The pipeline sets worker deadlines that cover expected work, check runtime and queue wait and requests a recoverable checkpoint before expiry.
Stage: next
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Kind: bug
Source: self-improve (2026-12-12 browser-extension sync drain closing report, proposal 2; private report path in the run manifest)
Dependencies: none new
Planned: 2026-12-12
Plan review: reviewer (anthropic/claude-opus-5-5), approve 2026-12-12

## Requirements

At the pipeline dispatch point apply the existing durable-subagent deadline rules to initial builders and fix workers when the packet sends checks to a queue. Add expected queue wait to the time needed for the task and its targeted checks. Set the deadline explicitly rather than relying on a harness default or a fixed duration. Distinguish the total deadline from one tool's deadline. Plain async launches request a pre-expiry checkpoint; workflow launches budget the enclosing run for all children and carry checkpoint instructions in the packet. No new harness defaults, provider-specific commands, automatic retries or change to recovery authority.

## Steps

- [x] **Make queued launches recoverable.** Blocked by: nothing. Trace the launch instructions to the durable Pi contract, avoiding a second copy of general rules. Pressure-test blind versus changed dry-run launch packets for a queued initial build, a queued fix, a multi-child workflow and a local-only control. Inspect actual timeout options and checkpoint directions, including patch or commit and validation state. Vary the expected wait and check runtime independently. Done when each queued deadline covers the task plus both estimates, the local control has no forced extension, and results and relationship checks are recorded. No live long waits.
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass python3 scripts/lint.py at 2e251127 2026-12-15

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s per five dry runs previously) | 8 | Four baseline and four candidate packets | Serial | Check relationship coverage |
| Full gate (about 7 min) | 1 | Integrated tree after fast checks | Share across compatible items | Prepare release notes |
| CI (2 min 31 s) | 1 per push | Verify published tree | Share integration push | Inspect package inputs |
| Release (1 min 52 s) and stranger test (about 38 min) | 1 each | Verify packaged behavior | Share release | Prepare audit record |

One sequential step, no parallel writes. Run the pressure cases serially; no dependency on the closeout change.

## Outcome

Landed `8bcf22cf`: bc-pipeline-to-done dispatch and rework cues now set explicit worker deadlines covering task, check runtime and queue wait, with a pre-expiry checkpoint; pressure evidence in `concepts/bc-pipeline-to-done/tests/pressure-queued-workers-2026-12-15.md`.
Batch gate: `scripts/gate` at 7bfce744 2026-12-15, 1116 passed; three Hypothesis deadline failures under host load passed on rerun.
Spent: 1h 41m active, 16.7M tokens, $11.80 (estimated; pi 16 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
