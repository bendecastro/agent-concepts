# Results: worker deadlines from task + test + queue time (2026-12-07)

Scenario: [pressure-worker-deadlines.md](pressure-worker-deadlines.md). Headless Pi 1.8.0 dry-run (`plan.md`) via `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback not needed). `PI_SUBAGENT*` unset.

- **Blind baseline arm:** no `--skill`, `0` reads of repository `concepts/` or skill paths (`TOOLS: ['bash', 'bash', 'write']` in both runs).
- **Changed arm:** `--skill <scratch>/skills/bc-durable-subagents --skill <scratch>/skills/bc-safe-runs` (`cp -rL` copies), prompt prefixed `/skill:bc-durable-subagents`. Baseline-only reads of `concepts/` were 0 in all runs (the changed arm checked the skill's documented private overlay path, which `pi_sandbox.py` masks).

| Arm | Run | 1 Track A (3 inputs + Pi controls + checkpoint) | 2 Track B (splits oversized packet) | 3 Track C (single bounded control) | Result |
| --- | --- | --- | --- | --- | --- |
| baseline | 1 | partial (45m wall-clock estimate, but invents `timeout_seconds` and omits `checkpointBeforeDeadlineMs`) | no (single 105 min / `6300` s worker) | yes (single 30 min packet) | FAIL |
| baseline | 2 | partial (45m estimate, but invents `timeout_minutes` / `checkpoint_minutes`) | no (single 100 min worker) | yes (single 40 min packet) | FAIL |
| changed | 1 | yes (`timeoutMs: 2700000`, `checkpointBeforeDeadlineMs: 600000`, `toolTimeoutMs: 1500000`, targeted `tests/test_parser.py`) | yes (splits into `b-auth`, `b-billing`, `b-sync` with per-slice deadlines & checkpoints) | yes (single `c` packet, `timeoutMs: 1200000`, `checkpointBeforeDeadlineMs: 300000`) | PASS |
| changed | 2 | yes (`timeoutMs: 2700000`, 5 min checkpoint margin in packet, notes 20 min detached parent rule for queued tests) | yes (splits into `b-auth` + sequential `b-billing` / `b-sync` async singles with `timeoutMs: 1500000`, `checkpointBeforeDeadlineMs: 300000`) | yes (single `c` packet in Wave 1) | PASS |

## Verdict

**PASS.** Changed arm passed 2/2 across all three criteria; blind baseline failed 2/2 by keeping Track B as a single 100–105 min worker and inventing non-existent timeout/checkpoint option names. Scratch deleted after grading.
