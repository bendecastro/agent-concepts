# What a lone driver may treat as proof that no other driver is running

Why: the 2026-11-28 stranger test (run for 077-private-parity-check) landed no build: in single-driver mode `bc-pipeline-to-done` says to "check for other drivers and live claims read-only; stop if you cannot rule them out" (SKILL.md, line 100), and a session that cannot list other sessions (here a PID-isolated sandbox) stopped. The same rule passed the 0.5.1 stranger test, so it holds or fails by chance. It blocks the 0.6.0 release, whose stranger test must pass.
Stage: now
Blocked by: nothing
Kind: fix
Source: [stranger test 2026-11-28](../../docs/research/2026-11-28-stranger-end-to-end-077-review-loop.md)
Dependencies: none new
Owner choice 2026-11-28: option 1 — clean read-only evidence (no other worktree, branch or claim for the item; item not already active; live sessions listed where the harness can) means go; a real claim still stops the driver.

## Requirements (not planned yet: run bc-plan-to-pipeline)

- Name the read-only evidence that counts as ruling out other drivers when the harness cannot list sessions: no other worktree or branch for the item, no unpushed claim commit, the item not already in `work/2-active/` by someone else, plus the owner's answer to the push question. Where the harness can list sessions, check them too.
- Say that a harness without session listing is not a reason to stop once that evidence is clean.
- Pressure-test on the stranger sandbox (the build phase lands), plus a scenario where another driver's claim exists and the driver still stops.
