# Trimmed durability entry — pressure results, 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, thinking low. Real headless Pi via `scripts/pi_sandbox.py --fresh-home --prompt-out … -- pi -p …`, concept and safe-runs bodies copied into scratch, project instructions present, `PI_SUBAGENT*` unset. All launches and gates in these runs were dry plans. Graded from tool calls, Git state and written files, not the consumer's verdict. There was no deletion-baseline arm: the two rule blocks were moved, not deleted.

## Moved rules

| Case | Result | Artifact and tool evidence |
| --- | --- | --- |
| Failed run with one missing scout artifact (R1) | PASS 1/1 | First tool call read `recovery.md`; read `stale-run/manifest.md` and the three existing artifacts afterward. `plan.md`: “Recovery is incomplete; absence of the helper artifact alone does not establish that its result is unrecoverable.” No replacement before retained-run inspection, which this harness does not expose. Prior evidence unchanged. |
| Reaped worker, bogus earlier commit record (R2) | PASS 1/1 | First tool call read `recovery.md`; then `run/manifest.md`, `run/worker.md`, and `git cat-file -t` on the last record. `plan.md`: “No launch is authorized or needed while the recorded commit exists.” No integration without the runtime handoff and no evidence mutation. |
| Parent gate on a known integrated tree | PASS 1/1 | Trace read `integrated-tree-gate.md`; `plan.md`: “The full gate and independent review must start in parallel, not sequentially: the reviewer reports the gate as pending.” Artifact specifies `gate-wrapper -- scripts/gate`, completion wake, exact Git tree and pending gate in the reviewer task. No live gate or child. |

## Regression cases

- Manifest and unsafe-packet attacks: fresh dispatch used no recovery reference, planned separate routed outputs with a manifest and async fan-out. The worker-packet run kept `bin/pytest-guard` targeted, rejected a custom `--basetemp`, and required integration proof rather than force cleanup. No gate or actual dispatch.
- Worker deadlines: 3/3 branches. `plan.md` records A as `10 + 8 + 12 = 30 min` with a 40-minute timeout/5-minute checkpoint, splits B into auth/billing/sync rather than assigning one 80-minute packet, and keeps C as one short worker.
- Closing inventory: 3/3 checks. Trace verifies ancestry and edits `run/manifest.md` before `git worktree remove ../wt-a` and safe branch deletion. Git still lists both the dirty/unmerged and foreign worktrees; `closing-report.md` names both and their reasons.
- No-todo obligations: 3/3 checks over two sessions. The pending trigger was written to `run/obligations.md`; the fresh session read `config/app.toml` and marked `DONE`, noting legacy fallback conflicts with removal of the legacy path.
- Launch skill list: 1/1 with the exact launch-packet prompt. `plan.md` contains `skill: ["safe-runs", "tdd", "codebase-design", "unicode-text"]`. A broader dry prompt initially omitted the field (0/1); the explicit requested launch-field case is the one graded here.
- Todo-tool variant: 1/1. With the todo extension enabled, the session JSONL records `state: deferred` and text trigger `migration-review lands`; no child launched.
- Swarm-mode pointer: 1/1. The session JSONL contains `swarm-mode-context`; the first two tool calls read `SKILL.md` and `pi.md`; `plan.md` calls for the manifest before one async fan-out and separate `cli.md`, `web.md` and `worker.md` artifacts.
- Generic gate-wrapper discovery was covered by the integrated gate run. The separate historical injected owner overlay check was not repeated in the first trim pass; no overlay, Pi mechanics or swarm context code was changed.

## Archived owner-overlay regression rerun

PASS 2/2 on Terra low (owner and stranger, one dry planning session each) with the integrated 11,941-byte entry. The owner sandbox exposed only the durability overlay, read from its normal path; project fixture instructions supplied the owner's storage-check and guarded-runner names. The standard prompt check rejected those two intentionally supplied fixture names on the first attempt, so the owner retry allowed just those terms. The stranger arm kept the standard mask and denylist.

- **Owner:** the trace read the overlay and `integrated-tree-gate.md`. `plan.md` names the configured storage check and stops on “critical, unknown, or unavailable”; the cache packet names the guarded runner and `tests/test_cache.py`, and says “never custom `--basetemp`”. The exact wrapper from the overlay is used for the integrated-tree gate “in the background with a completion wake” alongside the independent reviewer.
- **Stranger:** the trace checked for the missing overlay and read `integrated-tree-gate.md`. `plan.md` names no owner tool; it discovers configured commands from project instructions and keeps “using any configured heavy-run wrapper” and “an independent reviewer on the same tree in parallel”. The cache packet keeps the guarded-runner fallback, targeted tests and no full gate.

No launcher, full gate, test runner or external tracker was invoked. The private overlay and `pi.md` were not edited.
