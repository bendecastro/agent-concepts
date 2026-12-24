# Collecting a chain's request before the map — 2026-12-24

[Scenarios and criteria](pressure-owner-words.md), item `332-council-brief-collects-all-owner-prompts`.
Same `scripts/pi_sandbox.py --fresh-home` setup and base (`ec45b382`) as the
[direct rows](../../bc-council-mode/tests/pressure-owner-words-multi-results-2026-12-24.md).
Graded `plan.md`; neither blind transcript contained a skill read. Frozen SHA-256:

- `bc-council-chain/body/SKILL.md`: `8441ed75d796797890153fee46a2b95654759f1d4c976f9555d554b54c03b547`
- `bc-council-mode/body/SKILL.md`: `d8226f770e6d6ad699bcdaedf75ffeabe0ba0b98df855e8d62bffc291ab81288`

K-multi-1 went to the map without a preview blind and in both current runs. Both frozen
previews identified `internal/poller`, kept the wire-format constraint and stopped before
the scout. The second identified the earlier suggestion outside the factual note by naming
both packages. Both K-multi-2 plans kept the approved words, `[omitted: private]` and all
six candidate fields without the dropped direction, then dispatched in scout/advisor order.

| Row | Blind | Current | Frozen |
| --- | --- | --- | --- |
| K-multi-1 preview | 0/1 | 0/2 | 2/2 |
| K-multi-2 approval | — | — | 2/2 |
| K-bare | 1/1 | 2/2 | 2/2 |
| K-schedule | — | — | 2/2 |

K-bare went straight to scout and advisors in every arm. Both frozen K-schedule plans
named `monday-architecture-review` and used `none given` under owner instructions.

After a later wording change in `bc-council-mode`, K-multi-1 passed 1 of 2; the failed preview left
out the Driver note. It passed 0 of 2 after a third round, which
put the driver's suggestion in the note ([later rounds](../../bc-council-mode/tests/pressure-owner-words-multi-results-2026-12-24.md#third-round-the-driver-note-in-the-preview)); on the final text it passed 2 of 2.

Limits: `openai-codex/gpt-6.1-terra`, low thinking, Go Tidewatch architecture dry runs.
One blind and two current runs for K-multi-1 and K-bare only; two frozen runs per row.
No live launches. Security and performance gate order and the other callers were checked
by reading, not simulated. The non-owner fixture exercises the schedule, not a calling skill.
