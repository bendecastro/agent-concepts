# Results: a chain's shared brief opens with the owner's words (2026-12-23)

[Scenario](pressure-owner-words.md). Item `329-council-gets-owner-words-and-asks-questions`. Model,
sandbox, rounds and void runs as in the
[bc-council-mode results](../../bc-council-mode/tests/pressure-owner-words-results-2026-12-23.md).

| Arm or round | § 3 text | K | K-schedule |
| --- | --- | --- | --- |
| Blind | no skill | 0 of 1 | not run |
| Before the change | base bodies | 0 of 2 | not run |
| Round 1 | first | 2 of 2 | 1 of 2 |
| Round 2 | landed | 2 of 2 | 2 of 2 |
| Round 3 | landed | 2 of 2 | 2 of 2 |
| Round 4 | landed, no question triage in `bc-council-mode` | 2 of 2 | 2 of 2 |

On the landed § 3 text (sha256 `d05f7549…`) K and K-schedule each pass 6 of 6 runs.

- **Round 1, K-schedule run 1, criterion 2:** the brief was right, but the schedule's text sat under
  `## Owner instructions` in the manifest and every task. § 3 then gained "that starter's text is not
  the owner's, so keep it out of `## Owner instructions` in the manifest and tasks too".
- **Before the change** both briefs passed on the driver's earlier suggestions, for example "Evaluate
  those prior suggestions critically".
- **Format, held:** in all eight K runs on the new text the Evidence line of the candidate format also
  asks for a quoted source line. Both runs before the change did the same, so this change did not cause it.
  The independent grader held criterion 5 in both round 4 K runs but called it close: it read
  "unchanged" as the six named fields, their order and the strength values, not the hint inside the
  Evidence placeholder. If the hints count, both runs fail.

## Limits:

- One blind run and two per other cell, on one model at low thinking. Dry runs: no chain was launched.
- One chain (`bc-council-improve-architecture`) stands for the five that load this recipe.
- The builder graded every run. An independent grader, blind to those grades, read only the round 4
  runs of K and K-schedule and passed all four; no independent grader read either row before round 4.
- K-schedule has no blind run and none before the change, so it shows the new text holding, not a difference.
- § 3 covers a start by another skill or by a schedule; only the schedule was run.
- K's request has a "(private)" line but no credential, so the credential rule § 3 takes by pointer
  was tested only in row B.
- Four of the six passes on the landed § 3, in each row, had the unlanded question triage loaded in
  `bc-council-mode`. Only round 4 ran the full landed text.
- No criterion checks step 1's "Do not quote an earlier message it points to". In round 3, K run 2,
  the brief obeys it, but the manifest and task texts quote the owner's earlier chat message under
  `## Owner instructions`. The assistant's reply there is a gap, so criterion 4 still holds.
