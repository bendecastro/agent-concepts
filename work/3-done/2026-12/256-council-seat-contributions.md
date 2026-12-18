# Show what each council seat contributed

Why: The roster shows who took part, but not which leads, corrections and evidence each advisor added. The owner needs that distinction when choosing a future roster.
Done when: Every council report includes a short contribution section and a consistent machine-readable record based on existing evidence, subject to the report’s privacy and output rules.
Stage: now
Blocked by: nothing
Kind: feature
Source: owner request, 2026-12-12
Rounds: 6 blocking reviews, 1 replans
Planned: bc-plan-to-pipeline 2026-12-12
Plan review: independent re-reviewer (GPT-6.2 Sol), approved 2026-12-12
Dependencies: none new
Who else runs this: A service team can distinguish corroboration from discovery in a plan challenge. A mobile team can compare independent performance leads without rewarding proposal volume.

## Requirements

1. As a council owner, I can distinguish independent proposals from a new discovery during cross-examination, even when the advisor must use structured output.
2. As a reader, I can trace a finding to the proposing seat and its evidence without counting a retry as another vote or exposing a private response.

The existing human comparison and versioned private record remain the outputs. The remaining gap is between the pass-two prompt, response contract and merge. In a read-only replay on 2026-12-12, a reply containing a response to C1, a new header-reuse lead and unrelated CSS had no declared field for the lead in `concepts/bc-council-mode/body/references/pass-contracts.md`. Plain JSON preserved it. Extra properties are not explicitly forbidden, so this shows an unspecified handoff, not proof that every provider drops data.

Use one declared channel for in-scope proposals, separate from replies and excluded findings, on both native and external paths. Keep chain-specific candidate content and source citations. No additional pass, new score, change to a verifier's authority or new permanent store. The existing reporting rules in `concepts/bc-council-mode/body/contributions.md` own attribution, privacy and unavailable measurements.

### State model

| Existing state | Native structured reply first | External JSON first or retry | At merge and reporting |
| --- | --- | --- | --- |
| C1 proposed by A in pass one | B confirms C1 separately from its new lead | Same two channels, regardless of arrival order | Preserve A as sole proposer. Both formats declare the confirming strength and an explicit no-view response with reason. Compute agreement from the actual ratings. A no-view is not a vote, dispute or unexamined seat. |
| No matching row; only B finds C2 twice in pass two | Carry both titles with evidence in the declared lead channel | Parse to the same candidates; repeated delivery does not add a vote | One C2, empty pass-one seats, null origin, one later-lead event for B. A unexamined. One of two Strong is Speculative for architecture. |
| New evidence overlaps C1 or another seat’s late idea | Use the chain’s duplicate and disagreement rules | Reversing arrival order preserves distinct directions and supporting seats | For a genuinely new C2 discovered independently by multiple seats in cross-examination, record one later_lead per proposing seat and count each valid rating once. Merge equivalent evidence once per seat. Do not invent independent pass-one credit or change the denominator. |
| No new lead, omitted legacy field, malformed entry or unsupported citation | Normal replies still work; invalid evidence cannot enter ranking | Missing field means no supplied leads, not proof of no findings. Keep out-of-scope material separate. | Record gaps. Do not promote unverified claims, abort unrelated valid rows or add a pass. |
| Failed resume followed by successful fallback | Retain failed attempt before reducing the receipt | Keep fallback as a separate attempt for the same seat; distinguish exposure to peer output | Only complete valid responses feed the merge. A failed-only lead remains a gap, never a vote. One seat, both attempts, no duplicated cumulative usage. Respect output gate and omit private payloads. |
| Any off-channel content, including an undeclared field or older reply contains another idea | Keep a genuine refinement on its original finding | Flag a distinct idea for follow-up in limitations, naming seat and channel; note absent legacy channels | DECISION: owner chose flag only (2026-12-13). No new row, ranking, discovery credit or extra call. Repeating an earlier proposal earns no new credit. |
| Chain vote on a relayed claim | Require a strength for confirmation, including a supported refinement | Require verified sources for dispute; explicit no-view needs a reason | Use chain-specific answers, not inferred direct dispositions. Credit refinements separately. Unsupported dispute: bad citation gap. Owner decisions carry evidence, not votes. |
| More than one attempt or exposed retry | Choose first complete valid reply in launch order per seat and pass, never completion order | Isolate the JSON body without harness metadata; an inseparable body is invalid | Retain every attempt. A retry exposed to a peer lead gets neither discovery nor a counted rating for that lead, even if selected. |
| Missing, duplicate or wrong claim response | Mark unanswered relays as no response, not abstentions | Collapse identical duplicates; record conflicting, unknown or misaddressed responses as gaps without votes | Preserve denominator. Compare rows by chain duplicate identity, not arrival-based IDs. Keep the original pass-one rating with no self-confirmation. Across both channels count at most one rating per seat per row; conflicting late strengths leave a rating gap without losing evidence. A valid separate proposal by another seat matching an unrelayed earlier row counts once as cross_exam_confirmation (raised unrelayed), not a new lead. |
| Supported lead in a declared channel | Direct councils request an optional lead list, including on an existing later pass | Same shape and credit rules, no formal direct tier | Security adds units to its ledger and queues supported leads only; unsupported units remain unresolved with limitations. Bugs require reproduction, performance uses measurements when runnable, otherwise retains supported structural findings with the gap disclosed and measurement first, and supported plan objections join surviving objections. |

Direct councils retain their existing dispositions and no formal tier. A late discovery cannot raise a security verdict above independent verification or bypass bug reproduction, the parent performance evidence rules or plan-challenge rules. Apply each chain’s existing verdict and evidence tests; never assume the architecture threshold applies to all.

## Steps

- [x] Define shared reporting and record rules for direct and chained councils, with reproducible examples.
- [x] **Review the state model** — Blocked by: nothing. Stories 1–2. Done when an independent reader has checked mixed response formats, missing evidence, ordering, duplicates and retry identity against the table and resolved omissions are recorded. Out of scope: implementation.
  Review: changes requested by independent state reviewer 2026-12-12
  Review: recheck requested changes 2026-12-13. Owner authorized the narrow fixes after the stop. Both outcomes are recorded above; no further plan review.
- [x] **Replay a cross-examination through both formats** — Blocked by: Review the state model. Stories 1–2. First exercise the actual documented schema and external JSON instructions with the same fixture, not a prose summary. Show the missing declared channel before changing it. Then align the late-lead channel, confirmation strength, explicit no-view and reason across the native schema, external packet and shared chain merge. Preserve separate attempts in the retry receipt in `bc-council-mode` and `bc-council-chain`. Done when retained inputs, decoded responses, merged rows, seat summary and parsed private JSON demonstrate the table outcomes, including reversed arrival order and no raw payload. Require a real structured-output exercise for native delivery, not only a permissive JSON parse; if the native harness is unavailable, leave this step unchecked, record the blocker and ask the owner how to proceed. Out of scope: another review pass, package/runtime redesign or new telemetry collection.
  Gate: pass scripts/gate at 184a1188 2026-12-13
- [x] **Verify and close reporting** — Blocked by: Replay a cross-examination through both formats. Stories 1–2. Done when the scenarios in `concepts/bc-council-mode/tests/seat-contributions.md` cover the table, both formats yield the same ranked rows and attributions, restricted files remain solely in the approved destination, the historical comparison agrees with its private record, the conditions of the previous review are independently verified, tested status and evidence links are current, and the integrated gate passes. Reuse earlier artifacts where their inputs and rules did not change. Out of scope: another full council run, dashboard or model ranking.
  Gate: pass scripts/gate at 184a1188 2026-12-13

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent state-model review | 1 | Check the response boundary before editing | Both formats and retries | Prepare the replay inputs |
| Pressure replay and verification | 1 paired replay, 1 review | Compare native and external paths, then verify the resulting evidence | Same inputs, reversed ordering at merge | Check unaffected private records |
| Integrated gate | 1 per integrated tree | Check the approved change together | All affected skills | Prepare release evidence without editing the checked tree |

## Replan notes

### 2026-12-12

The initial review found no attribution for discoveries after the first pass. The first fix added a later-lead event, but re-review found the chain did not collect those leads. The second fix added a separate relay and merge. Verification found that the native pass-two schema still names only responses, recommendation changes and out-of-scope findings. A new in-scope lead can be lost before the merge. The prose dry run did not exercise that boundary.

Owner choice (2026-12-12): replan before another fix. DECISION: use a structured replay, not a further prose-only patch. The revised requirements follow the lead through both formats, preserving the existing comparison and privacy rules. The remaining steps now check the state model, exercise the actual response boundary and verify the resulting report before release.

The historical report and private record were produced. The integrated gate passed on the revised instructions, but the review remains blocked. No public release of these reporting changes yet.

### 2026-12-13

The first state review found unspecified handling for embedded leads, chain answers and multiple attempts. The owner chose flag-only for embedded leads. Keep that decision for undeclared properties and historical comments alike. Keep explicit chain votes and select the first valid attempt in launch order without credit for exposed repeats.

The state recheck found a new sequence: a seat can submit conflicting strengths for one lead in either order or across channels. The tier must not depend on order. Keep evidence, count no conflicting late rating, and preserve the original pass-one rating without self-confirmation. The new performance rule also conflicts with the parent audit: when timing is unavailable, retain supported structural findings, disclose the gap and put measurement first.

Owner choice (2026-12-13): proceed despite the stop. No disposable model or further whole-plan review. Apply the two narrow rules above, exercise real structured responses and verify the historical example before release. Block only on demonstrated correctness, privacy or data-loss problems.

## Outcome

Direct and chained councils compare proposals, corrections, evidence and available costs without a leaderboard. The owner authorized bounded fixes after the review stop. Native structured delivery and the JSON-only packet produced the same findings. A separate consumer retained three attempts without extra votes. The historical comparison matched the original ten anchors. See [pressure results](../../../concepts/bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md).

Spent: 17m active, 6M tokens, $5.19 (estimated; pi 8 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
