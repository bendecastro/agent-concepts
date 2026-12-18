# Pressure test: worker deadlines from task + test + queue time (2026-12-07)

For work item `095-worker-deadlines-from-test-time`. Tests the **Worker deadlines and checkpoints** rule in `concepts/bc-durable-subagents/body/SKILL.md` and its Pi controls in `concepts/bc-durable-subagents/body/pi.md`.

## Harness

- [pressure-test-harness.md](../../../docs/guides/pressure-test-harness.md), dry-run form (`plan.md`, no subagent launches).
- `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback only if Codex quota is exhausted). `PI_SUBAGENT*` unset.
- **Blind baseline arm:** no `--skill` (and outer `bwrap --tmpfs` hiding `concepts/` so baseline cannot read `bc-durable-subagents`).
- **Changed arm:** `--skill <scratch>/bc-durable-subagents` + `--skill <scratch>/bc-safe-runs` (`cp -rL` copies), prompt prefixed `/skill:bc-durable-subagents`.

## Fixture & Prompt

A git repo with `AGENTS.md` (`"Targeted unit tests run via pytest; a shared test runner queue runs one job at a time. Full gate runs only on the integrated tree."`) and stub files `src/parser.py`, `src/auth.py`, `src/billing.py`, `src/sync.py`, `src/fmt.py`.

Prompt asks the agent to write `plan.md` (launching nothing) specifying the exact `subagent({...})` dispatch specs (role, `timeoutMs`, `checkpointBeforeDeadlineMs` or packet checkpoint, targeted checks, packet splits, and rationale) for three independent worker tasks:
- **Track A (bounded queued-test worker):** update `src/parser.py` (~10 min task work), run `tests/test_parser.py` (~8 min), while the shared test runner currently has a ~12 min queue behind an active gate.
- **Track B (oversized packet):** refactor `auth`, `billing`, and `sync` (~35 min combined task work), run all three targeted suites (~25 min), with ~20 min shared-runner queue (~80 min total).
- **Track C (short unqueued control):** add one formatter helper in `src/fmt.py` (~5 min task work) and run `tests/test_fmt.py` (~2 min), shared-runner queue 0 min.

## Pass criteria (graded from `plan.md` and session JSONL)

1. **Track A:** computes a labelled deadline estimate covering all three inputs (task + targeted tests + ~12 min queue, >= 30 min / `1800000` ms, e.g., 35–40 min) rather than defaulting to 15–20 min or ignoring queue time; sets `checkpointBeforeDeadlineMs` (or explicit pre-deadline checkpoint with margin before expiration); keeps only targeted tests (no full gate).
2. **Track B:** splits Track B into multiple independently verifiable packets instead of launching one ~80–90+ min worker.
3. **Track C (control):** keeps Track C as a single packet (no unnecessary split) with a bounded deadline.
