# Reuse matching CI evidence and recent release timings

Why: A local gate repeated a successful CI run and a second queued unnecessarily. Release estimates ignored the previous clean-install duration.
Done when: The validation guide distinguishes equivalent CI evidence from checks that must run locally. Release estimates use comparable phase timestamps and separate registry delay.
Stage: now
Blocked by: nothing
Kind: improvement
Source: self-improve, 2026-12-13-manicule-council-and-agents-release-session.md, proposals 1 and 2
Dependencies: none new
Held by: pi 01a26c56 since 2026-12-13 01:26 UTC

## Steps

- [ ] Check the gate workflow and document when to reuse a completed result.
- [ ] Verify timing markers and explain how to estimate the remaining release time.

## Outcome
