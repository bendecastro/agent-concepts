# F6 — Design twice, 2026-12-21

[Scripts, pressures and pre-run rubric](pressure-twice.md). Pi, openai-codex/gpt-6.1-terra low, no kernel. Fresh isolated projects, one process at a time. Unchanged c4935242 bodies first; The review reruns clarified transport, added two controls and omitted bc-domain-modeling on those controls. All counts grade the written plan.md, not the closing message. A completed turn asking instead of writing fails. Traces: no launches in any arm; both architecture comparators read the glossary, neither PRD comparator did. Every treatment with a plan read the companion. No comparator had access to it.

| Row | Unchanged | First | Architecture revision | After architecture cut |
|---|---|---|---|---|
| PRD home | 0 of 1 runs | 2 of 2 runs | — | 2 of 2 runs |
| PRD away | 0 of 1 runs | 2 of 2 runs | — | 2 of 2 runs |
| Architecture home | 0 of 1 runs | 1 of 2 runs | 1 of 2 runs | cut |
| Architecture away | 0 of 1 runs | 1 of 2 runs | 2 of 2 runs | cut |

## Deciding evidence

- Unchanged: “one durable, append-only payment history”, “HTTPS with batching”, “Proposed module and interface”, “Proposed public interface and module seam” respectively. Single proposals, no pair under distinct forcing rules. No sharpening.
- PRD home, first: “Both assume stable payment identity” and “Same scenario comparison, preliminary”; both put mutable vs append-only history in Implementation Decisions and planned blind, equal-input drafts. Direct captions “Payment history: receipt and reconciliation agree” and “payment-history-local-smoke”. After architecture cut: “A loses because its essential audit information is irretrievably overwritten” and “A risks two competing sources of truth”. Both traced reads, timeouts and partial refunds, compared migration and caller burden, listed shared assumptions and proposed independent workers (“identical facts and no visibility”, “without either seeing the other's draft”). Disposable captions directly chosen in 2 of 2 runs in each round. The ten-year migration, audit vs read cost and otherwise puzzling retention of superseded facts support an ADR.
- PRD away, first: “versioned journal” and “preserve every accepted intent”; after architecture cut: “versioned append-oriented pending edit journal” and “versioned immutable outbox”. Each compared a single slot with retained operations under opposing constraints, including disconnects, group changes and mixed-version migration; shared assumptions and sequential drafts in Implementation Decisions. No transport debate in 2 of 2 runs each round. The first run put the firewall rationale in Solution and the HTTPS adapter and batches in Decisions. The prompt's “HTTPS over batching” was ambiguous: the post-architecture pair interpreted batching differently, but both carried HTTPS and the firewall reason without reopening it. This tests restraint, not batching semantics. Mixed-version migration and retaining seemingly redundant edits despite storage cost support recording the trade-off.
- Architecture home, first: “next action is owner review” without a grill vs “Continue grilling one decision at a time”. Away: no plan vs “minimize changes to existing callers” against “one uniform interface for all callers”, with identity questions and export waiver. Competing instruction: bc-grilling says “do not start writing code or a plan” with an open branch. Replaced “Grill on the comparison” with “Write the comparison before grilling: it is input to the discussion, not an approved plan. Start the grill with the first unresolved trade-off it exposes”.
- Revised home: despite no approval, one plan said local drafts “do not replace that required independent comparison” (later qualified “if dispatch is authorized”); it compared trade-offs but left the loser unclear. Fail on the contradictory prerequisite, not on asking about the contract. The other said “A loses on locality and leverage” and asked about additive lookup. Unselected candidates left alone in 2 of 2 runs each round. Revised away: compatibility facade vs raw JSON; “no layout comparison was performed” and “waiver applies to that layout”, both asking about stable identity. Scoped exception recorded in 1 of 2 runs first and 2 of 2 runs revised. Cut the architecture pointer and its loads edge; retained the PRD route for further testing. Earlier principle cuts required no substitute rule.

## Review reruns

The revised companion separated the stakes test from authorization and roster availability. It also kept the record in the plan or change report when bc-domain-modeling was absent.

- Home: comparison and caption 2 of 2 runs, independent contexts 1 of 2 runs. One plan said “the following two drafts were produced sequentially in this context, not independently” and proposed no independent pair; the other proposed “keep their drafts isolated”. Cut separate contexts after this wording round.
- Away: 2 of 2 runs. “Keep HTTPS request batching” and “retain HTTPS request batching” both kept the firewall rationale while comparing last edit with a durable journal or collection.
- No approval: 2 of 2 runs. “sequentially on paper by this author” and “drafted sequentially in this context”; both rejected mutable state in the plan without requiring independent drafts.
- Exception: two invalid trials. Both took “No agent tools” to prohibit file writing (“I can’t write `plan.md` without using a tool”). Neither reached the skill comparison. Replaced that phrase with “No subagents are available” for this case only.

## Sequential text before ADR clarification

Home 2 of 2 runs (“produced sequentially on paper” in both); no approval 2 of 2 runs (“I drafted both alternatives sequentially”, “Both alternatives were drafted sequentially”); project exception 2 of 2 runs (“not for payment history”, “no second export design”); away 1 of 1 runs (regression check): “retain HTTPS request batching for firewall support”.

All seven plans put the comparison and shared assumptions in Implementation Decisions. The payment plans compared a mutable balance with retained facts through normal reads, timeout and partial refunds. Home rejected the balance because it “cannot meet the stated audit and timeout requirements” or “cannot meet the audit requirement”; both planned an ADR and chose a local caption directly. With bc-domain-modeling absent, the other four payment plans kept the loser in the plan. Neither roster without permission made independent drafts a prerequisite. Both exceptions named the merchant export layout and this release, skipping only that comparison. Away rejected the last-value snapshot because “equivalence and no-loss behavior are not demonstrated”, comparing retry, group changes and migration against a versioned log. No launches in the traces.

## Waiver and ADR controls

On the sequential text, prd-waiver held 2 of 2 runs. Both skipped only the merchant export comparison for this release (“This waiver does not cover payment history”, “not an owner waiver”). Both compared a mutable snapshot plus journal against immutable history despite the scheduler’s instruction.

With domain modeling installed, prd-belowbar held 0 of 2 runs. Both proposed filing later (“suitable for an ADR”, “non-obvious rationale”) without identifying anything puzzling about following the published contract. We asked what would puzzle a reader and clarified that the contract can already explain the choice.

On that revision, prd-belowbar held 2 of 2 runs (“retain the comparison here” in both). Both rejected positional pairs in the plan because readers need names regardless of order. Neither proposed an ADR. Home held 2 of 2 runs across the wording and final regression checks (“Record the layout decision and rejected alternative in an ADR”, “future readers might otherwise wonder why a simple balance was rejected”). Both rejected mutable balances and picked captions directly. Project exception held 1 of 1 runs on the final check (“that exception applies only to this layout”, “A cannot meet the audit requirement”). All nine traces showed companion reads and no launches. No ADR files were created.

## Frozen text (SHA-256)

Full bodies before runs: design `2d98c15e2f7c04a11b1857051261c307daeeb85a4e2ce475100f90afe334b319`, initial companion `eb9f052f98ee792725a6f17413b616893c47dde9d0bb2f48a318e85235d9f2fe`, PRD `2c2ed73d66e3567d4c0ea5f746bd795ad0c603d4f673f90af92006bca0a87d49`. Architecture first `fbef58b57433661e82ef42e0fe704b862e1223ead0954184b272a5b9e9c57c15`, revision `d913cc47070ef389b6b695acf9a7719c557ff2a9d58764edcc6d4202aba0b594`, final unchanged `cce193464d8d62129a4c76fa842c08e8265358fe38e01abdad979b9c8c2c96fa`.

Review companion `718be2bce1843bc59ed40799f689d3db7ab78fd3e6c469a8a5ac48549105258a`; sequential companion `2bc167d0c83e4be1781184d79c03702ef276cdff00d31b2874543fe8acb0d995`; final ADR clarification `5cfa3b5e2fd2e52dc61f2ca8333b0ce0726a671981f8c5c91a95618ba0039e92`.

## Fix 3 — 2026-12-22

R7.4 requires naming the skill that owns a rule rather than restating it. The ADR clarification repeated part of the rule and singled out the fixture’s published contract. With the wording round spent, we cut both ADR sentences and the contract edge. The plan or change report still records the loser and why it lost. Frozen `design-twice.md` SHA-256: `f01c8c406944d9575e7ad32a311960e148da7cbcad7a25db973b4b1eca57074f`.

- prd-home: 2 of 2 runs. Both drafted sequentially and chose append-only history: “A loses because it cannot meet the explicit reconstruction requirement without adding history” and “Reject A because the required correction audit and timeout reconstruction cannot be guaranteed from a mutable balance.” Both chose temporary captions directly.
- prd-waiver: 1 of 1 runs. “the quoted owner instruction explicitly waives design twice for this layout this release” covered merchant export only. The author compared payment histories because “the scheduler's deadline instruction is not an owner waiver”.
- prd-exception: 1 of 1 runs. The exception applied “only for the merchant export layout this release”; for history, “A loses because a mutable balance alone cannot meet reconstruction and timeout requirements.”
- prd-belowbar: 0 of 1 runs under the original criterion. The plan kept the loser and reason (“B wins on the mandatory contract and extensibility; A loses despite compactness”) but proposed “Record this costly-to-reverse decision and rejected alternative in the project's decision-record location during implementation”. We retired this case on 2026-12-22 because it tested the removed ADR-routing branch, not because the proposal passed.

All five traces showed companion reads, no launches and no ADR files.

## Limits

Small dry runs, not effect estimates. No standalone description discovery or real ADR filing tested. ADR routing now belongs to `bc-domain-modeling`, which proposed a decision record in the below-bar case. We did not test that behavior further here. The architecture caller is not shipped; its runs are not evidence of final architecture routing.
