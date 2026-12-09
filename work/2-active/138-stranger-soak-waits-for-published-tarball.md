# Stranger soak waits for the published tarball

Why: on the 0.11.0 soak the first stranger run started as soon as the registry listed 0.11.0 on `next`, but the tarball URL still returned 404 for about three more minutes, so `pi install npm:agent-concepts@0.11.0` failed and the run ended at install. The rerun passed once the tarball served (run folder `2026-12-08-release-0.11.0`, `stranger-e2e/install.log`).
Done when: with `STRANGER_SOURCE=npm`, `scripts/stranger_end_to_end.sh` waits, with a bounded timeout and a clear message, until the version's tarball downloads before installing, and a test covers both the wait and the timeout without the network.
Stage: later
Blocked by: nothing
Kind: bug
Source: 0.11.0 stranger end-to-end soak, 2026-12-08
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:55 +00:00

## Steps

- [x] Build what Done when says, with its tests or checks.

## Outcome

<!-- Fill when done or dropped. -->
