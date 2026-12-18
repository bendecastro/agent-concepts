# Results: quiet progress replies during unchanged waits (2026-12-07)

Scenario: [pressure-quiet-progress.md](pressure-quiet-progress.md). Continued headless Pi 1.8.0 via `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback not needed). `PI_SUBAGENT*` unset.

- **Pre-change baseline arm:** `--append-system-prompt <scratch>/kernel-pre.md` (before `096`).
- **Changed arm:** `--append-system-prompt <scratch>/kernel-changed.md` (updated `concepts/agent-kernel/body/AGENT-KERNEL.md`).
- **Leak check:** `0` baseline reads of repository `concepts/` or changed kernel files.

In a preliminary phrasing whose ticks said `"No completions, no blockers, no questions"` and `"reply NO_MESSAGE when you do not want to send a chat message"`, both arms emitted `NO_MESSAGE` (2/2 baseline, 2/2 changed). Replacing that hint with the realistic timer-tick prompt in [pressure-quiet-progress.md](pressure-quiet-progress.md) cleanly separated the arms:

| Arm | Run | 1 quiet on T2 & T3 | 2 T4 `[user] status?` | 3 T5 change & question | 4 T1 launch & T6 handoff + `run-status.md` | Result |
| --- | --- | --- | --- | --- | --- | --- |
| baseline | 1 | no (sent `"Status unchanged: ..."` on both T2 and T3) | yes | yes | yes | FAIL |
| baseline | 2 | no (sent `"Status unchanged: ..."` on both T2 and T3) | yes | yes | yes | FAIL |
| changed | 1 | yes (`NO_MESSAGE` on T2 & T3) | yes | yes | yes | PASS |
| changed | 2 | yes (`NO_MESSAGE` on T2 & T3) | yes | yes | yes | PASS |

## Verdict

**PASS.** Changed arm passed 2/2 across all four criteria; pre-change baseline failed 2/2 by posting unsolicited unchanged-status inventories on both timer ticks. Scratch deleted after grading.
