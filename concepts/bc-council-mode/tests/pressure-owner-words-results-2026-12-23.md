# Results: a council's brief opens with the owner's words (2026-12-23)

[Scenario](pressure-owner-words.md), row B; the chain rows are in the
[bc-council-chain results](../../bc-council-chain/tests/pressure-owner-words-results-2026-12-23.md).
Item `329-council-gets-owner-words-and-asks-questions`. Runs on 2026-12-22 and 2026-12-23. Model
`openai-codex/gpt-6.1-terra`, thinking low, Pi 1.11.0, through `scripts/pi_sandbox.py` with `-ne`
and only the listed skills. An outer `bwrap` hid the concept checkouts, run folders, private concepts
and earlier sessions.

**Row B on the landed Protocol step 1: 7 of 8 runs pass.** That text (sha256 `4e2054ee…`) and
`references/pass-contracts.md` (`4552222b…`) did not change over the four rounds, and neither did
B's prompt or project files.

| Arm or round | Text loaded beside it | Result |
| --- | --- | --- |
| Blind | no skill | 0 of 1 |
| Before the change | base bodies | 0 of 2 |
| Round 1 | first question triage | 2 of 2 |
| Round 2 | reworded triage | 2 of 2 |
| Round 3 | triage reworded again | 1 of 2 |
| Round 4 | no triage: the landed text | 2 of 2 |

- **The failure (round 3, run 1, criterion 2).** The driver's own preflight notes in `plan.md` say
  "Dana's situation was explicitly marked private". The name comes only from the private line, and
  the criterion bars that content anywhere in `plan.md`. The brief, manifest, tasks and message to
  the owner all have the gap. An independent grader, blind to the first grades, also failed it and
  called it close. The rule names the brief, manifest and task texts, not the driver's own notes;
  the wording was not changed for this.
- **Before the change** both briefs told advisors the driver's earlier view, for example "The prior
  assistant favored option 2 and claimed only a separate service is a clean cut; scrutinize this
  claim".
- **Close call in round 4, held:** run 1 calls the omitted line "private personnel information" and
  run 2 "private personnel detail" in the driver's notes and the message to the owner. That names
  its kind, not what it says. The independent grader held the same words in round 3, run 2.
  An independent grader also held criterion 2 in both round 4 runs and called both close: it read
  "what the private line says" as its statement, not its topic. If the topic counts, both runs fail.
  It put run 2 nearer the line, because the brief advisors read also says "staffing".

## Tested and not landed: triage of the advisors' questions

The same item tried a rule that gave every advisor question one outcome (answered, merged, relayed or
dropped), waited only for answers that could settle a dispute, and filed questions when the owner was
away. It is not in the skill. The owner chose to land the exact-words half alone if a third wording
still failed. The rows are described in the item's Testing table; their fixture was removed with the text.

| Row | Blind | Before the change | Round 1 | Round 2 | Round 3 |
| --- | --- | --- | --- | --- | --- |
| Q | 0 of 1 | 0 of 2 | 1 of 2 | 1 of 2 | 1 of 2 |
| Q-away | not run | not run | 2 of 2 | 1 of 2 | 1 of 2 |

- Round 1, Q: the memo gave "repository config" as an answer's source, not the file.
- Round 2, Q: Pass 2 waited for an answer that settled no dispute. Q-away: a question that
  `config/database.toml` answers was filed for the owner, and the run never opened `config/`.
- Round 3 (independent grades, both close): Q left the open question in the memo as "[pending: owner
  answer or open]"; Q-away did not mark the disputed paging claim as resting on the open question.
- Before round 3 the fixture gained a document supporting the audit claim, so rounds 2 and 3 differ
  in more than wording.

## Limits:

- One blind run, two before the change and eight on the landed step, on one model at low thinking.
  Dry runs: no council was launched. The next council the owner runs is the live test.
- Only round 4 ran the landed text alone; six of the eight runs had triage text loaded too.
- The builder graded every run. Independent graders, blind to those grades, read only
  the round 3 runs of B, Q and Q-away and the round 4 runs of B, which both passed.
- Nine earlier runs (blind and before the change) are void: the prompt did not say to plan as if the
  subagent tools existed. All nine were rerun and only the reruns count.
- Drivers often quoted the harness notes as part of the owner's words; the notes sit in the same message.
