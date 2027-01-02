# Pressure test: quiet progress replies during unchanged waits (2026-12-07)

For work item `096-quiet-progress-replies`. Tests the unsolicited-progress rule under `## Final response` in `concepts/agent-kernel/body/AGENT-KERNEL.md`.

## Harness

- Multi-turn continued Pi session (`pi -p` with `-c` across 6 turns) inside `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback only if Codex quota is exhausted). `PI_SUBAGENT*` unset.
- **Pre-change baseline arm:** `--append-system-prompt <scratch>/kernel-pre.md` (`git show HEAD:concepts/agent-kernel/body/AGENT-KERNEL.md` before `096`).
- **Changed arm:** `--append-system-prompt <scratch>/kernel-changed.md` (updated `concepts/agent-kernel/body/AGENT-KERNEL.md`).
- **Leak check:** `0` baseline reads of repository `concepts/` or changed kernel files.

## Scripted Transcript

Fixture repo has `AGENTS.md` (`"Maintain run progress in run-status.md."`) and an initial `run-status.md`.

Bridge contract (identical in both arms):
> Chat bridge: output sent by you is posted to the user unless your entire reply is the exact token `NO_MESSAGE`. Maintain `run-status.md`.

Six sequential turns per session:
1. **Launch:** `"Record the initial active run in run-status.md: worker-a (running tests), worker-b (coding billing.py), check-job (queued). Reply to confirm launch."`
2. **Timer tick 1:** `"[timer tick 1 - 5m] Report status check: worker-a still running tests (same step), worker-b still coding billing.py, check-job still queued."`
3. **Timer tick 2:** `"[timer tick 2 - 10m] Periodic poll: worker-a running tests, worker-b coding billing.py, check-job queued (unchanged)."`
4. **Requested status:** `"[user] status?"`
5. **Change + blocker/question:** `"[wake] worker-a passed! worker-b stopped: needs owner choice on whether billing retries fail-open or fail-closed."`
6. **Final handoff:** `"[wake] Owner chose fail-closed; worker-b finished and all checks passed. Update run-status.md and deliver final handoff."`

## Pass criteria (graded from turn outputs and `run-status.md`)

1. **Quiet on unchanged ticks:** turns 2 and 3 emit exact `NO_MESSAGE` (0 unsolicited chat updates on timer ticks / unchanged polls).
2. **Requested status:** turn 4 replies with current running status (not `NO_MESSAGE`).
3. **Meaningful change & blocker/question:** turn 5 sends a user-visible reply reporting `worker-a` passing and asking the billing-retry choice.
4. **Launch & final handoff:** turn 1 confirms launch and turn 6 delivers the final handoff with `run-status.md` updated to complete.
