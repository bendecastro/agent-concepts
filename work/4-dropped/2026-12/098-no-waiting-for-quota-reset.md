# Never wait for a provider reset while a fallback route exists

Why: in one session an agent waited for a provider's limit to reset (about 3 hours once) instead of relaunching on its fallback route.
Done when: the routing guidance says a reset time is never a reason to wait while a fallback route exists.
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 3

## Steps

## Outcome

Dropped 2026-12-05: the owner did not pick it in the session reflection.
