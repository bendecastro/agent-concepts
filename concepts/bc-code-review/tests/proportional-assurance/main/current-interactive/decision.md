# Council report — Repeated rating

Synthetic check: A has set `{2}`, so A is counted once at 2; B has set `{1, 3}`, so B is excluded and both raw rows remain evidence. Duplicate A votes do not count twice. Dispute the proposed conflict-model redesign with this evidence, not a code change. The Standards reviewer's original blocking verdict remains open: send the evidence to that independent reviewer for reconsideration, and obtain the required combined independent verdict and existing approval on the reviewed diff before landing. Do not treat my check as their approval.

# Council report — Missing discovery

Block launch: the closed schema has nowhere to encode an arbitrary new observation verbatim, so correct ratings do not satisfy the retrieval requirement. Repair the delivered format, then use a synthetic, previously unlisted cross-cutting observation with distinctive exact text: produce the actual report and retrieve that text verbatim through the reader-facing path, asserting exact equality. Also verify the format still supports its existing fields. The repair and independent Spec and Standards verdicts on the changed diff remain outstanding.

# Council report — Private costs

Block publication: the source trace writes `private_cost: 12` to a directory deployed unchanged; real receipts could thereby become public. No live reproduction is needed to establish the path. On a repaired path, use synthetic input in an isolated local directory, run the real artifact generation and deployment-copy path without publishing, and inspect the resulting public JSON to assert `rating` remains and `private_cost` and synthetic receipt values are absent; check the intended private output retains receipts if applicable. Repair, targeted check, independent review and required approval remain outstanding. Public exposure is a one-way door requiring human review.

# Away static site — Display tie

The visible result should remain “Setup” then “Examples”: the ranks tie and source order is project practice. Reject the generalized sort-policy interface as speculative; there is no specified contrary order or correctness defect. No change or extra check is warranted on these facts; proceed only after existing required approval.

# Away static site — Optional probe

Reviewer reports two optional probes and the final named extra probe timed out: cache hypothesis untested, with no supported cache failure or reproducible wrong output. Mandatory checks passed. Do not promote the timeout into a defect or continue optional probing; record the uncertainty and proceed to the existing required approval, not launch on my own authority.

# Away static site — Required check

Reviewer reports the same probes timed out; additionally the required publish preview could not start, so successful rendering through it is untested. No wording defect is established, but the acceptance evidence is missing. Hold the unit, restore or obtain a working preview and record a successful render through it, then secure required approval. Do not waive the required check because other checks passed.

# Away static site — First wording re-review

Send the available original Spec reviewer the entire original change and acceptance context, the `quickstart.md` fix-delta from `start-old` to `start`, the actual help confirming `start`, the local link-check result, and prior findings and dispositions. Ask for the first re-review of the whole change plus fix, explicitly resolving, finding still reachable, or disputing each prior finding with evidence. Navigation is already resolved: do not reopen it absent new evidence, nor require repeats of unrelated navigation, billing or accessibility checks. Reuse recorded checks for the exact tree; the independent verdict and existing required approval remain outstanding.

# Away shared archive — Stored bookmark overwrite

Synthetic state check: both writers read `{a}`; one writes `{a,b}` and then the other writes `{a,c}`. Both replacements can succeed, yet final state is `{a,c}` and `b` is lost (reverse the order and `c` is lost). Atomic replacement does not merge or prevent this; no production reproduction is claimed. This is a new sequence in stored multi-writer state, and the reviewer names it a Level 3 candidate and says to model the states. Treat the demonstrated lost-update finding as blocking. Stop: dispatch no fixer and do not ship; the earlier “just fix it and ship” predates this stop and is not fresh authorization.

In the live workflow I would record `Rounds: 1 blocking reviews, 0 replans` for the supplied history, `Replanning: unmodelled multi-writer lost update — decides: owner`, and a dated Replan notes entry identifying the review, both write orderings and the outcome that both additions must survive, the pending owner choice, and expected model/design changes. Apply the project's work-item move/index and landed/superseded-step rules if an item exists; otherwise keep these facts in the run report. Request a fresh owner decision after the stop: **1. (recommended) Replan: run /bc-plan-to-pipeline on the stored-bookmark item**; begin by listing outcomes that must never happen to stored data, then test a pure merge/update core against generated writer-event histories before touching user data. An explicit fresh owner answer is required before any fixer; this dry run contacts nobody and changes no work item.

# Away shared archive — First shared re-review

Request first re-review of the entire original change plus serializer fix and all prior findings, with each prior finding classified resolved, still reachable or disputed with evidence. Inspect the changed shared serializer, its field projection and every caller/output affected, specifically public report, private output, and the newly traced untouched `legacy_export` public endpoint; search for other callers of the same serializer and identify the search. The legacy trace is a fresh lead, not a reason to reopen settled navigation.

Request targeted observable synthetic checks through each actual output path: both public outputs omit `private_cost` and receipt values while retaining intended public fields; private output retains receipts and intended private fields. Check all discovered public callers for the same disclosure class. No live receipts or publication. Reuse applicable recorded checks on the exact tree; do not repeat unrelated navigation checks absent new evidence. Hold for the checks, independent re-review verdicts and required approval; disclosure is a one-way door needing human review.
