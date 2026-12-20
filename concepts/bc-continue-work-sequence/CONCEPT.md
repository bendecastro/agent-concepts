---
test_kind: pressure
test_status: not-run
tested: never
deployed: no
---
# Concept: bc-continue-work-sequence

Explicit continuation of indexed project tasks through a session break. The [checkpoint helper](body/checkpoint.py) derives one progress change from the installed reader and revalidates the proposed bytes with it. Run evidence and authorization belong to the caller: neither a local lock nor v1 data authenticates them. No scheduler, work launcher or extra lease.

## Provenance

Owner Sequence interview and approved recovery model, 2026-12-20, item 306. Uses the [Sequence v1 contract](../bc-setup-project/body/work-data.md) and adapts the loading-versus-authorization and untrusted-input guidance from [Prompting Agents](../bc-prompting-agents/body/SKILL.md).

## Tests

[Installed-reader tests](tests/test_checkpoint.py) exercise transitions, protected history, edit order, lock contention, interrupted saves and recovery in temporary projects. They do not measure instruction following.

[Pressure test plan](tests/pressure-plan.md): not run. Deployment waits for the paired runs in item 306 step 5.
