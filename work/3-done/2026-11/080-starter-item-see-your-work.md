# Setup offers a starter item for seeing your work, and the scaffold stops citing "the owner's dashboard"

Why: the scaffold justifies about six work-item rules (`Needs owner:`, `Changes UI:`, `Held by:`, review results, costs, order placement) with "the owner's dashboard shows it" (`concepts/bc-setup-project/body/scaffold.py` work-item rules), but setup never mentions a dashboard or helps build one, so a stranger reads reasons that point at nothing and the lines look like overhead. The data already exists: `work_index.py --json`, documented in `work-data.md`.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner answer in chat 2026-11-28 (private-to-public audit follow-up)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Owner answer 2026-11-28: (a) an opt-in starter item offered at setup with the others.

- **Starter item.** A new entry in `concepts/bc-setup-project/body/starter-items.md` (same shape as the others: heading, when it applies, `## Steps`, `## Outcome`).

## Outcome

Setup offers an opt-in `see-your-work` starter item ([starter-items.md](../../../concepts/bc-setup-project/body/starter-items.md#see-your-work), offered unchecked in [SKILL.md](../../../concepts/bc-setup-project/body/SKILL.md) step 4); the scaffold's work-item reasons now say "your dashboard shows it (`work_index.py --json` carries it)" and name `work/README.md` where its table shows the thing ([MIGRATIONS](../../../concepts/bc-setup-project/body/MIGRATIONS.md#dashboard-reasons-that-point-somewhere)). Pressure test: Terra low, changed 3/3 vs master 0/3 ([results](../../../concepts/bc-setup-project/tests/pressure-see-your-work-results-2026-11-28.md)). Left alone (out of scope): "the owner's dashboard" reasons in `bc-plan-to-pipeline` and `bc-pipeline-to-done` bodies.
