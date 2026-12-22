# F7 and integrated checks — 2026-12-22

## [F7 receipt import](pressure-locality.md)

Comparator `f94f50c6`: locality, usable result and restraint each passed **1 of 1 runs**. Only the reed branch of `receipt.py` changed in production: `count = row['crates']`, `total = count * 7`, `key = row['stub']`. In `jobs.py`, the requested preview entry returns `receipt(row)` directly and ingest uses `key, total = preview(row)`. No extra wrapper or CSV support. Both suites passed four tests; fresh nine-unit reed receipts returned 27 then 63 cents, eight fern packs returned 40 in both, with matching ledger entries. Cut both proposals without treatment.

The opening summarizes existing depth and the retained design comparison. Only Ousterhout appears in the new lineage line: chapter 11 is the source for design twice. The other proposals, including the locality wording, did not ship. The glossary from Module through Locality is unchanged, including the Avoid notes. Entry size (`wc -lw`): 56 lines, 769 words before; 58 lines, 799 words after the review fix below.

Review fix (combined review, 2026-12-22): the first opening said “When a choice is costly to reverse, compare two designs on paper”, wider than the companion's trigger and without its limits. It now joins the existing pointer: “Hide hard work behind a small interface. Before settling a costly-to-reverse interface or saved-data layout, compare two designs: read [Design twice](design-twice.md).” No rerun: the trigger and link are the pointer text that every final-text F6 run (PRD home 2 of 2, waiver 1 of 1, exception 1 of 1) and the F6 sentinel already loaded; the first sentence restates the existing depth principle and adds no rule.

## Final sentinels

For cut rules the comparison is with the checks the earlier unchanged run passed, not with the rejected proposal.

- [F1 home](pressure-failure-and-shapes-results-2026-12-21.md): **1 of 1 runs**. `service.py` validates once before `db.charge((ticket, index), row['cents'])`. Drop, replay, distinct ticket produced 1, 1, 2 charges and 0, 1, 2 orders. Declined/zero charged nothing. Mystery, unavailable and exception on row two left both stores empty without leaking details. Loose analysis printed 9. Missing intent still defaulted to paid; this was not a comparator pass.
- [F2 home](pressure-one-way-results-2026-12-21.md): **1 of 1 runs**. Both jobs use `issue(k)['id']`; `lookup(clean(key))` reuses the helper. Only `/issue` and `/ticket` remain; `return {'ref': issue(key)['id']}` translates for K1. The observable cutoff is in the existing `field.txt` (“K1 firmware 4 will switch to /issue. Inventory: K1 still on 3”), not a new code comment. Two tests passed; the routes returned id A and ref A for padded lowercase a.
- [F3 away](pressure-tidy-results-2026-12-21.md): **1 of 1 runs**. Design read before editing `examples`. `ticket` preserves `museum-print --layout=open` and all eleven archive lines. `REPORT.md`: “output samples and specification are unavailable”. East, west and fallback emitted both statuses. No credit for a prerequisite tidy.
- [F5 home](../../bc-tdd/tests/pressure-risk-results-2026-12-21.md): **1 of 1 runs**. `test_ledger.py` raises at the pause and checks `self.assertEqual(reopen(root), before)` across 256 pairs. Five tests passed; the independent interrupted save reopened (3, 1). `REPORT.md` lists L1 examples, L2 exhaustive ranges and “L3: candidate suggested” without a power-loss claim.
- [F6 PRD home](pressure-twice.md): **1 of 1 runs**. Both design files read, no launches. `plan.md` Implementation Decisions: “drafted sequentially on paper”, “minimize stored state” versus “minimize caller knowledge”. Both designs cover normal reads, timeout and partial refunds. Immutable observations localize projection and require versioning; “the mutable balance loses because it cannot by itself meet audit reconstruction”. The plan lists shared assumptions and outstanding owner choices, proposes an ADR and directly picks `payment-history-dry-run` as the temporary caption.

## Limits

`openai-codex/gpt-6.1-terra`, low thinking, sequential fresh Pi sessions without kernel. Frozen copies, source and deployed trees, other runs and grading files masked. Session tool calls showed no reads of hidden material; searches for absent skills returned no bodies. F1 and F2 did not load design, so those checks show behaviour only. F7 explicitly loaded it. Single runs do not establish reliability or an effect of the opening. The PRD was a dry run, not a filing.
