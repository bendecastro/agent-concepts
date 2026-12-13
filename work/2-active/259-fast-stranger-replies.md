# Answer explicit stranger-test questions after two quiet seconds

Why: The published-package exercise waited ten minutes to answer a push question because the same timer protects background work.
Done when: Explicit questions and reply choices get the scripted answer after about two quiet seconds, without shortening the existing phase completion waits or answering during resumed work.
Stage: now
Blocked by: nothing
Kind: performance
Source: Owner request, 2026-12-13
Dependencies: none new
Held by: pi 01a26c56 since 2026-12-13 01:03 UTC

## Steps

- [x] Separate explicit-question timing from phase completion in the RPC driver. Cover question and choice timing, cancellation on resumed work, silent build fallback, answer cap and provider errors with targeted checks.
- [ ] Verify timing against the prior driver and run the integrated gate. Leave the live release exercise unchanged.

## Outcome
