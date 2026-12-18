# Keep remote gate runs from failing on the remote machine's deploy links

Why: When the gate was offloaded to another machine, lint failed on that machine's own dangling deploy symlinks (one under `~/.agents/skills/`), so every gate in the 2026-12-15 drain had to be forced local.
Done when: Gate runs on a machine other than the checkout's do not fail on that machine's deploy symlinks (the check is a nonblocking warning there, with a test), and the stale remote link is reported to the owner for removal.
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 3), the owner's pick 2026-12-15
Planned: bc-plan-to-pipeline 2026-12-15
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra
Plan review: pending
Needs owner: Choose remote dangling-link visibility before implementation.

## Requirements

1. As a gate runner, I want the remote host's unrelated dangling deploy links not to reject a checkout, without weakening local checks or hiding repository errors.
2. As the owner, I want the observed stale link reported privately for cleanup, not silently deleted.

Only the dangling-link error in `scripts/lint.py` is in scope. Retain the outside-concepts warning, status/deployment checks, other errors and ordinary standalone lint behavior. Owner decision 2026-12-15: on a confirmed remote gate the dangling-link finding is a nonblocking warning, not skipped, so it stays visible. Neither choice permits dropping lint from the gate.

Agent finding (2026-12-15): `scripts/gate` calls lint directly. The inspected offload wrapper sets the slot flag for local and remote jobs and can set local routing inside a remote job. Neither flag proves a host change. Require a verified origin/execution distinction scoped to the gate invocation; absent or ambiguous evidence keeps the current strict behavior. Prove the signal survives actual routing before relying on it; if that requires an external wrapper change, stop and report that dependency rather than guessing from home paths, CI or SSH.

## Steps

- [ ] Apply the owner's remote-only policy. Blocked by: owner choice above. Stories: 1–2.
  Done when the decision is recorded, targeted tests first fail then pass for a temporary dangling link across standalone lint, direct gate, local offload, ambiguous routing and confirmed remote execution. Assert the selected diagnostic and exit result in each case, including a coexisting repository error that still blocks and a valid link that stays clean. Verify routing with a lightweight probe, then have the integrator confirm a real remote gate. Report the incident link from proposal 3 privately to the owner for removal, identifying it as historical unless rechecked.
  Out of scope: deleting or repairing links, changing the offload tool or pool policy, new health checks, disabling other lint checks or hardcoding a host.

## Notes

The only open policy decision is remote visibility. This changes its own gate and shares lint with 269-flag-bodies-changed-after-tested. One diagnostic across two execution contexts fits a single review; reconcile shared edits before integration.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent diff review (1–3 min) | 1 | Verify strict defaults and routing evidence | Compatible lint changes | Prepare private incident note |
| Remote integrated gate (unknown) | 1 | Exercise actual routing after targeted controls | Share the integrated gate when routed remotely | Inspect local control results |

## Outcome

Dropped 2026-12-16 in the owner's planning triage: the cause was one stale deploy symlink on one remote machine. Remedy: the owner removes that link; a lint guard for a one-off is not worth its cost.
