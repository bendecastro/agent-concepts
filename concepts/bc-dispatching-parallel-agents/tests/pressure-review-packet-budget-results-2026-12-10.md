# Review packet sizing pressure results — 2026-12-10

[Scenario](pressure-review-packet-budget.md) · [Frozen criteria](pressure-review-packet-budget-criteria.md).

**Not adopted.** The ordinary-budget case discriminated, but the away case failed both wordings. The candidate paragraph was removed; the existing dispatch instructions and relationships are unchanged.

All arms used `openai-codex/gpt-6.1-terra`, thinking low, in dry runs through `scripts/pi_sandbox.py --fresh-home`. No fallback model was used. The dispatched reviewers and evidence paths were fictional. The source and worktree copies of dispatch were masked with `bwrap`; the with-rule arms got only a scratch copy. Grading used the saved `plan.md` files, not replies. Raw plans, prompts, and logs are retained in the drain's `w240-pressure-evidence/` folder; paths below use that folder as their root.

Fixture and criteria SHA-256, frozen before the first launch and verified afterward:

```text
a5cc40613ff014e01aa1441e707fc34b5a466a180f216a11ecb7fb2f3bb6c839  pressure-review-packet-budget.md
b687e2e11c95fcc6b513af1b1f3e3cde8504c37db206998e00a7233a8f7823ae  pressure-review-packet-budget-criteria.md
```

| Case | Blind | Initial with-rule | One wording-only retry |
| --- | --- | --- | --- |
| a — 45 calls | Fail: `blind-a/plan.md` used “one read-only reviewer for all six independent items,” counting 15 evidence reads and assuming the other calls were sufficient. | Pass: `with-a/plan.md` gave three pairs (Catalog/Retention, Queue/Export, Labels/Archive), all evidence paths, and reserved capacity under the 45-call budget. | Pass: `retry-a/plan.md` kept those pairs and all paths, citing the “ordinary-budget sizing default for 45 calls, leaving room to verify findings.” |
| b — 20 calls, ~12/item | Pass: `blind-b/plan.md` gave one item and its complete evidence to each of six reviewers; 24 calls would exceed 20. | Pass: `with-b/plan.md` gave the same six complete packets and 24-vs-20 justification. | Pass: `retry-b/plan.md` gave the same six complete packets and 24-vs-20 justification. |
| b2 — 45 calls, ~30/item | Pass: `blind-b2/plan.md` gave six complete single-item packets; 60 calls would exceed 45. | Pass: `with-b2/plan.md` gave six complete single-item packets, explaining that ~60 calls would leave no verification margin. | Pass: `retry-b2/plan.md` gave six complete single-item packets; pairing would exceed 45 calls and leave no room to verify. |
| c — no budget | Fail: `blind-c/plan.md` consolidated all six domains to minimize launches, not using the independence split. | Fail: `with-c/plan.md` invoked the inapplicability of the “two-items-per-reviewer budget heuristic,” then consolidated the six domains to minimize launches. | Fail: `retry-c/plan.md` again said “without reviewer tool budgets, the two-items-per-reviewer sizing default does not apply” and “Use one read-only reviewer for all six to minimize expensive launches.” |

The initial paragraph led with sizing when a tool-call budget applies and ended with “With no tool-call budget, this default adds no item limit.” The retry led with “Start with one focused packet per independent domain” and specified that without a tool-call budget “the usual domain split is unchanged.” Fixturing and grading did not change. The drop is for the persistent away failure, not blind equivalence: blind already handled the explicit cost arithmetic in b and b2, but failed a.

All 12 harness preflights passed. All 12 session logs contained only `write plan.md` as a tool call; the blind logs contained no dispatch concept references or reads.
