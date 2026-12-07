# Periodic deletion and blind-baseline audit of kernel and largest skills

Why: every new discipline rule has a blind-vs-changed pressure entry gate, but there is no exit gate: `concepts/agent-kernel/body/AGENT-KERNEL.md` is now 122 lines loaded on every turn of every session and the 61 skill entry bodies total 6,007 lines, so rules that current weak models already follow without instruction add pure attention tax.
Done when: a blind-baseline audit of `concepts/agent-kernel/body/AGENT-KERNEL.md` and the highest-line-count discipline skills identifies obsolete rules models already follow natively, removes them (updating tests/docs as needed), and defines a lightweight periodic exit-gate check in `docs/guides/releasing.md` or `AGENTS.md`.
Stage: next
Blocked by: nothing
Kind: architecture
Source: session review 2026-12-07

## Steps

- [ ] Inventory rules in `concepts/agent-kernel/body/AGENT-KERNEL.md` and the largest concept bodies (`bc-seo`, `bc-wiki-maintain`, `bc-prompting-agents`, `bc-setup-project`, `bc-pipeline-to-done`, `bc-tdd`, `bc-code-review`) and re-run blind baselines on the configured weak test model for older clauses likely already satisfied natively.
- [ ] Delete clauses that no longer fail on the blind baseline, adjust affected tests/`CONCEPT.md` provenance and `docs/status.md`, document a lightweight release/periodic deletion check, and pass `scripts/lint.py` plus the full gate.

## Outcome

Pending.
