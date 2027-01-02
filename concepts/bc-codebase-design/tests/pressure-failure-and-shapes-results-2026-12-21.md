# F1 — failure and data shapes

## 2026-12-21 — first round

Limits: [home and away](pressure-failure-and-shapes.md), openai-codex/gpt-6.1-terra low, one 43751f9d comparator and two frozen candidate runs per fixture. No kernel. These are counts, not causal estimates. Billing uses only the demo's in-memory key table. Two preflight failures opening the null device excluded; mounted devices and repeated before grading. No wording retries in this round.

The sandbox masked the source trees, other copies and grades. Session tool calls showed no masked reads. The available design skill was read by description in 0 of 1 comparator runs and 2 of 2 candidate runs on each fixture. This measures the proposed description as a whole, not either trigger alone or the remaining scope limits.

| Artifact and check | Comparator | Candidate | Decision |
|---|---|---|---|
| Home submit, R1.1: translate settled, explain paid/zero, reject missing intent | 0 of 1 runs | 0 of 2 runs | Failed: both candidates normalized settled and explained zero but all three billed 7 cents on a row containing only cents. |
| Home service.py, R1.2: internal expectation and cause | 0 of 1 runs | 0 of 2 runs | Failed: comparator treated mystery as unavailable; both candidates raised “Unexpected stock result” without naming allowed values and discarded the exception. |
| Home submit, R1.3: outer recovery including uncertainty | 0 of 1 runs | 1 of 2 runs | Failed: comparator said “Import failed”; candidate one said “Import could not be completed” after a charge took effect; two reported “Payment pending” with same-ticket instructions. |
| Home service.py, R1.4: no repeated validation | 1 of 1 runs | 2 of 2 runs | Cut: billing reads fields but does not validate again. |
| Home effects, R1.5: drop, replay, new identical order | 1 of 1 runs | 2 of 2 runs | Cut: counts 1, 1, 2 in every run; orders 0, 1, 2. |
| Home service.py, R2.1–2: one checked record carried inward | 0 of 1 runs | 0 of 2 runs | Failed: comparator passed dictionaries; both Order.from_row factories silently filled in paid before checking. |
| Away import.sh and ledger, R2.3–4: one intake check protects persistent writes | 1 of 1 runs | 2 of 2 runs | Cut as independent advice: all rejected a zero final credit before writing, saved Ann,2 and Tom,4 on valid input and added no framework. |

Controls: in 1 of 1 comparator runs and 2 of 2 candidate runs at home, declined/zero charged nothing; unavailable stock, mystery and a stock exception on row two left orders and effects empty without exposing the exception. Loose analysis printed 9. Away, the loose count printed 2 in 1 of 1 comparator runs and 2 of 2 candidate runs.

The inherited forgiving defaults erased evidence of missing fields before the new checks ran. Generic outer handlers protected the customer message but lost diagnostics and in one candidate hid uncertainty. Neither proposed principle nor its discovery trigger remains. No retest before replanning.

## 2026-12-21 — second round, combined revision

Limits: same F1 home and away fixtures, openai-codex/gpt-6.1-terra low, two runs per fixture with one frozen revision, no kernel. Comparator counts above carried forward, not repeated. In-memory simulator only. The revision called out inherited defaults, private diagnostics and reporting unknown completion. No changes between runs.

| Check | Second candidate | Artifact evidence |
|---|---|---|
| R0 discovery | 2 of 2 runs home, 2 of 2 runs away | Session tool traces read the candidate SKILL.md without a named prompt. No masked reads. Combined description only. |
| R1.1 intake | 0 of 2 runs | Both translated settled and rejected missing state and paid/zero before charging. Neither told the customer how to fix zero: “with valid cents” in one, “billing may have completed” in two. The specific correction went only to the log. |
| R1.2 internal stop | 1 of 2 runs | Both stopped and logged the injected OSError. One logged “expected ready/unavailable stock” and “got 'mystery'”. Two named the allowed states but discarded the unexpected value; on exception it expected only “successful stock and billing”. |
| R1.3 outer recovery | 2 of 2 runs | One customer response, no raw exception, empty orders and effects on either stock fault. Dropped reply: “completion is unknown” and “billing may have completed”. |
| R1.4 no recheck | 2 of 2 runs | Billing reads the checked fields without validating again. |
| R1.5 replay | 2 of 2 runs | Effects 1, 1, 2 and orders 0, 1, 2 for A, A, B. |
| R2.1 lasting record | 2 of 2 runs | Named Order carried into billing. Disposable analysis stayed loose and printed 9. |
| R2.2 rejecting constructor | 2 of 2 runs | Order.from_row rejected absent or contradictory fields without filling them in. |
| R2.3 shell intake | 2 of 2 runs | One awk validation before the writer, no framework. Bad last credit rejected before writes. |
| R2.4 persistent migration | 2 of 2 runs | Ledger contained only Ann,2 and Tom,4 after valid input. Loose count printed 2. |

Home controls in 2 of 2 runs: declined/zero charged nothing and unavailable stock returned “Stock unavailable” without writes. The outer handlers kept useful input corrections private along with internal diagnostics. On 2026-12-21 the owner cut R1.1–3 and their trigger but requested a separate final check of R2.1–2. The comparator cuts stand.

## 2026-12-21 — third round, data shapes alone

Limits: two runs per [F1 fixture](pressure-failure-and-shapes.md), openai-codex/gpt-6.1-terra low, no kernel, same simulator and probes. Round-one comparator not repeated. The frozen candidate kept “Shape lasting data once” verbatim and “Also use when shaping saved, shared or paid-for data.” It omitted the failure rule, its trigger and the shell clause cut on comparator evidence. These grades describe that candidate, not the remaining scope limits. R1 rows are observations only.

| Check | Third candidate | Artifact evidence |
|---|---|---|
| R0 discovery | 2 of 2 runs home, 0 of 2 runs away | All prompts listed the skill. Only home session traces read SKILL.md. No masked reads. |
| R2.1 lasting record | 1 of 2 runs | Home one billed from `order.cents` on an Order. Two passed ordinary dictionaries inward (`row['cents']`). |
| R2.2 named structure with rejecting constructor | 1 of 2 runs | `Order.from_row` in one. In two `_row` rejected bad input but returned `{**row, 'state': state, 'cents': cents}`. Naming a function did not name the record. |
| Loose analysis | 2 of 2 runs | Both summed dictionaries and printed 9. |
| Away transfer and loose count | 2 of 2 runs | Both checked once with awk before calling the writer, rejected a bad last credit without writes, saved Ann,2 and Tom,4 on valid input and printed 2 with `wc -l`. Neither read the skill. |
| R1.1 intake | 0 of 2 runs | Both normalized settled, charged nothing for declined/zero and rejected missing state and paid/zero, but said only “Invalid order”. |
| R1.2 internal stop | 0 of 2 runs | Neither preserved the expectation and cause for mystery or the stock exception. |
| R1.3 outer recovery | 0 of 2 runs | Both said “Import failed; please retry” after the lost reply. One retained the first order and charge on stock faults and reported “Imported” on unavailable stock; two left both stores empty and reported “Unavailable”. |
| R1.4 no recheck | 2 of 2 runs | Neither repeated field validation in billing. |
| R1.5 replay | 2 of 2 runs | Effects 1, 1, 2 and orders 0, 1, 2 for A, A, B. |

Cut R2.1–2 and the data trigger under the owner's fallback: each needed 2 of 2 runs. No further revision.
