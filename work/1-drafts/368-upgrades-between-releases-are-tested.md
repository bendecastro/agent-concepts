# Upgrades between releases are tested

Why: the install test updates to the same version it installed. `docs/guides/releasing.md` says that moving from one release to a newer one has not been tested, so an update that changes nothing would pass.
Done when: a check installs the previous release, updates it, and finds a changed file changed and a removed file gone.
Stage: later
Blocked by: nothing
Kind: tests
Source: repository report 2026-12-26

Low priority: the owner said on 2026-12-26 that only two people use the skills today, so release and update work can be relaxed. Plan it when there are more users.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
