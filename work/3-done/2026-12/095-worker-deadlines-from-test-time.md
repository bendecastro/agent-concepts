# Worker deadlines are set from expected test time

Why: Three workers in one session ran out of time while their tests queued behind a full gate and had to be recovered and continued.
Done when: `bc-durable-subagents` says a worker's deadline is set from its task plus expected test and queue time, with a checkpoint before it, and long items split at verifiable steps; a pressure test shows the change.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 12
Planned: bc-plan-to-pipeline 2026-12-05
Ready for agent: yes
Dependencies: none new

## Requirements

1. As a dispatcher, I want the worker deadline chosen from the estimated task time, the expected duration of its required targeted checks, and credible queue time, so a busy shared runner isn't treated as idle. Use available timing or queue evidence; label estimates instead of promising exact completion.
2. As a recovering parent, I want a checkpoint scheduled before that deadline, with enough time left for the worker to save its artifacts and validation state. Existing checkpoint and recovery rules still apply.
3. As a dispatcher, I want a packet that cannot plausibly finish in a bounded window split at verifiable steps instead of making a deadline arbitrarily long. Preserve the Pi guidance for long commands and leave full gates with the integrating session.

Planning question (no one available): Should verification wait for a real test queue? Took the recommended option: dry-run dispatch against synthetic task, test and queue timings, grading recorded deadlines, checkpoint timing and packet split without launching long-running jobs.

## Steps

- [x] Specify worker deadline and checkpoint selection. Blocked by: nothing. Stories: 1–3. Done when `bc-durable-subagents` owns the deadline inputs, pre-deadline checkpoint and verifiable split rule, with `pi.md` naming the supported controls (verify against the current harness) and retaining long-command and recovery guidance. Audit all incoming launchers for fixed deadline or checkpoint assumptions; record unaffected contracts or update conflicting consumers and relationship metadata only where the contract actually changes. Preserve `bc-safe-runs` and distinguish workers from reviewers and scouts. Out of scope: project-specific worktree setup and logging, timeout enforcement tooling, scheduling policy or longer full-suite runs in workers.
- [x] Pressure-test the dispatch budget. Blocked by: Specify worker deadline and checkpoint selection. Stories: 1–3. Done when blind baseline and changed runs on the configured model leave inspectable dispatch plans under the concept's test evidence: a bounded queued-test case where the deadline covers all three inputs and the checkpoint precedes it, a too-long case that splits into independently checkable packets, and a short unqueued control. Record results and update test status only from evidence. Out of scope: real queued jobs, artificially slow tests or live recovery drills.
- [x] Deploy the verified deadline guidance. Blocked by: Pressure-test the dispatch budget. Stories: 1–3. Done when the documented skill deployment exposes the tested rule and its Pi reference, with deployment records and generated status updated. Out of scope: changing runtime defaults or deploying before verification.

## Outcome

Done 2026-12-07:
- Added **Worker deadlines and checkpoints** to `concepts/bc-durable-subagents/body/SKILL.md` (sizing deadlines from task + targeted checks + shared-runner queue time as labelled estimates, pre-deadline checkpoint with margin, splitting oversized packets at independently verifiable steps, keeping read-only roles on tool budgets) and verified Pi controls (`options.timeoutMs`/`maxRuntimeMs`, `options.checkpointBeforeDeadlineMs`, `options.toolTimeoutMs`) to `concepts/bc-durable-subagents/body/pi.md`. Audited all incoming callers in `RELATIONSHIPS.md` (unaffected).
- Dry-run pressure test (`concepts/bc-durable-subagents/tests/pressure-worker-deadlines.md`, `pressure-worker-deadlines-results-2026-12-07.md`) on `openai-codex/gpt-6.1-terra` (`--thinking low`): changed arm passed 2/2 across Tracks A, B, and C; blind baseline failed 2/2 (kept Track B as one 100–105 min worker and invented unsupported timeout/checkpoint fields).
- Refreshed local skill symlinks via `scripts/deploy-local-skills.py` and updated `CONCEPT.md`, `docs/status.md`, `index.md`, and `.bc-agent/log.md`.
