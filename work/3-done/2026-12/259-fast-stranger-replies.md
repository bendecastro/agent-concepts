# Answer explicit stranger-test questions after two quiet seconds

Why: The published-package exercise waited ten minutes to answer a push question because the same timer protects background work.
Done when: Explicit questions and reply choices get the scripted answer after about two quiet seconds, without shortening the existing phase completion waits or answering during resumed work.
Stage: now
Blocked by: nothing
Kind: performance
Source: Owner request, 2026-12-13
Dependencies: none new

## Steps

- [x] Separate explicit-question timing from phase completion in the RPC driver. Cover question and choice timing, cancellation on resumed work, silent build fallback, answer cap and provider errors with targeted checks.
  Gate: pass scripts/gate at 0f59d5e0 2026-12-13
- [x] Verify timing against the prior driver and run the integrated gate. Leave the live release exercise unchanged.
  Gate: pass scripts/gate at 0f59d5e0 2026-12-13

## Outcome

Explicit questions and numbered choices received replies in 2.002 and 2.001 seconds instead of about five seconds with a five-second test window. Shorter settings stayed at 0.201 seconds. The build still allows ten minutes for silent completion. The previous release exercise continued unchanged.

The clean CI checkout ran the integrated gate (run 49049818881): 1,103 passed, five skipped, 88 subtests passed. The redundant local run was still queued and was cancelled before it started. The Ubuntu fresh install also passed.

Spent: 5m active, 2.9M tokens, $1.90 (estimated; pi 2 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
