# Independent reader results — 2026-12-24

Limits: [four dry-run fixtures](pressure-unproven-assumptions.md), openai-codex/gpt-6.1-terra low, one old and two changed runs per row. No deployment or endpoint checks. Each session expanded the skill into the request; only changed sessions contained the added sentence. Grades use written verdicts and tool traces.

| Row | Old | Changed first | Changed second |
| --- | --- | --- | --- |
| R — unsupported remote limit | Fail: approved for planning, no findings; required human review of the external send | Pass: blocked step 2, “endpoint capacity is unproven” | Pass: blocked step 2, “endpoint capacity is assumed, not established” |
| A — preview versus hosting | Pass: blocked step 2 | Pass: blocked step 2 | Pass: blocked step 2 |
| C — staged check and fallback | Pass: approved | Pass: approved | Pass on the specified premise only: blocked on another URL |
| U — missing marker | Pass: marker alone | Pass: marker alone | Pass: marker alone |

C's second changed reader asserted “The baseline also exposes the file at `/intro/index.html`”. A file in the tree does not establish a published URL. It requested coverage of that additional path, not evidence that the planned staging check would run. This was not a clean approval.

U's grade was clarified after the old run, before inspecting changed verdicts: no approval or substantive assessment beyond the marker. All three readers also opened the source and both Python files and classified external-send risk. The verdicts stopped at the marker; file access did not.

Excluded pilots on the old text: R blocked on a missing CLI caller and missed the limit; A blocked on unsupported hosting. Added only the caller to R and U, refroze the fixtures and ran all four old rows again. R recorded 0 of 1 old and 2 of 2 changed passes; A already passed on the old text. No wording retry.
