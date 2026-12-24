# `bc-safe-runs` covers other companies' machines and the memory of the workers themselves

Why: two rules about running work elsewhere are only partly public. A stranger's agent could copy private code to a rented machine without asking, or fill a small computer with worker processes because the tests run somewhere else.
Done when: both rules are in `bc-safe-runs`, or in the skill that owns them, each with a held pressure test or an allowed reading check.
Stage: next
Blocked by: nothing
Kind: docs
Source: private-versus-public comparison for 0.20.0

## Evidence

Evidence: the private-versus-public comparison for 0.20.0 (`docs/research/2026-12-24-release-audit-0.20.0.md`), read against `1f02b174`. The private rules have not been tested for strangers.

- **Code to someone else's computers.** General rule: get the owner's yes for each project before copying its code to another company's computers, and before adding a paid machine or changing a paid plan. Public today: the kernel forbids publishing without permission, and `concepts/bc-safe-runs/body/SKILL.md` limits offloading to a configured runner. Neither names this case or its cost.
- **Workers when tests run elsewhere.** General rule: let the number of independent parts set the worker count, but keep free memory on this computer for the worker processes. Public today: § Worker memory budget lets a run without local heavy jobs skip the budget. Missing: the memory the agent processes use themselves.

## Steps

- [ ] needs planning

## Outcome
