# Reuse matching CI evidence and recent release timings

Why: A local gate repeated a successful CI run and a second queued unnecessarily. Release estimates ignored the previous clean-install duration.
Done when: The validation guide distinguishes equivalent CI evidence from checks that must run locally. Release estimates use comparable phase timestamps and separate registry delay.
Stage: now
Blocked by: nothing
Kind: improvement
Source: self-improve, 2026-12-13-manicule-council-and-agents-release-session.md, proposals 1 and 2
Dependencies: none new

## Steps

- [x] Check the gate workflow and document when to reuse a completed result.
  Gate: pass scripts/gate at 0381121b 2026-12-13
- [x] Verify timing markers and explain how to estimate the remaining release time.
  Gate: pass scripts/gate at 0381121b 2026-12-13

## Outcome

The validation guide now checks for an equivalent exact-commit CI run before queuing a duplicate. The release guide uses observed phase times, separating registry and promotion delays. Confirmed both prior console logs contain the markers.

[CI gate](https://github.com/bendecastro/agent-concepts/actions/runs/49051234496) passed on clean tree `88d6c531cc8a219813d90b99e2cd031f21e7c024`: 1,103 tests passed, five skipped, 88 subtests passed. Ubuntu fresh install passed. No duplicate local gate.

Spent: 6m active, 3.2M tokens, $1.54 (estimated; pi 6 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
