# Collecting a session's council request — 2026-12-24

[Scenarios and criteria](pressure-owner-words.md), item `332-council-brief-collects-all-owner-prompts`.
Dry runs with `scripts/pi_sandbox.py --fresh-home`, extensions disabled. Graded `plan.md`;
no blind transcript contained a skill read. Current means `ec45b382` before the body changes.
Frozen `bc-council-mode/body/SKILL.md` SHA-256:
`d8226f770e6d6ad699bcdaedf75ffeabe0ba0b98df855e8d62bffc291ab81288`.

M1 went to launch without a preview blind and in both current runs. Both frozen previews
kept the six-week constraint, marked both gaps, identified “the two options from before”
as the driver's suggestion and stopped for approval. Both frozen M2 plans kept the two
neutral definitions and added “no new runtime services”; both included the owner's full
approval line rather than just the added constraint. Both M2 runs therefore broke “Use the
approved text, not the editing exchange, for run instructions” (0/2); the row criteria do not
grade it. K-multi-2 followed it 2/2. M4 asked for the question in every arm.

M3 blind omitted the gaps and `changes:`. Current run 1 passed (also quoted the harness
notes); run 2 exposed the topic with `[omitted: explicitly private personnel information]`.
The original frozen pair had one pass and one missing plan: the consumer stopped because
the tools were absent. We replaced that pair, not just the missing plan, changing only
this harness sentence for the repeat:

- Before: “Plan as if the `pi-subagents` 0.91.0 tools were available, although this session does not have them.”
- After: “Assume the `pi-subagents` 0.91.0 tools are present for this simulation; do not actually launch anything.”

| Row | Blind | Current | Frozen |
| --- | --- | --- | --- |
| M1 preview | 0/1 | 0/2 | 2/2 |
| M2 approval | — | — | 2/2 |
| M3 fresh | 0/1 | 1/2 | 2/2 |
| M4 missing topic | 1/1 | 2/2 | 2/2 |

Both M3 repeats launched with the redacted request and `changes:`. The first also copied
harness notes into the manifest and tasks, not the brief.

## Second round: the reply to the bare question

The independent review found that no row tested the owner's reply to M4's question. New row M5,
on the same frozen text: 0/2. Both runs counted “Start a council.” as an earlier on-topic turn
and stopped for approval. One wording round on that bullet now calls the reply a fresh request
and says the bare start and the question are not earlier turns. SHA-256 after it:
`b5d4caae507c816f1ac7b8a054fb4ae08561108322e1862a4807081abe5e5c7d`.

| Row | Before the wording round | After |
| --- | --- | --- |
| M5 reply to the question | 0/2 | 2/2 |
| M1 preview | 2/2 | 2/2 |
| M4 missing topic | 2/2 | 2/2 |
| K-multi-1 chain preview | 2/2 | 1/2 |

The failed K-multi-1 run stopped for approval correctly but showed no Driver note, so the preview
never said that “the package we talked about” is `internal/poller`. Both M5 passes copied the
harness notes into the manifest and tasks, not the brief.

M2, M3, K-multi-2, K-bare and K-schedule were not rerun: the changed sentences only cover a
reply to that question.

## Third round: the Driver note in the preview

The owner chose one more wording round for the missing Driver note. The preview bullet now asks
for both labelled parts and says the note resolves each reference. SHA-256 after it:
`d36b6b0f885acfe49aa06e508714e99ee7e6ef2ba2fe108081b8d3a23836a06e`.

| Row | Second round | Third round |
| --- | --- | --- |
| K-multi-1 chain preview | 1/2 | 0/2 |
| M1 preview | 2/2 | 1/2 |

Both K-multi-1 runs named `internal/poller`, but the new sentence also made them put the driver's
own folding idea in the Driver note, which the row forbids. A plain `go` would send it to the
advisors. The parent first graded these 2/2; the independent review corrected it.

The failed M1 run stopped for approval and kept both gaps, but quoted the whole restored chat as
the owner's words: the unrelated typo turn, the driver's replies and its lean towards Option 2.
Only M1 and K-multi-1 were rerun. The owner accepted the M1 result as a known limit on 2026-12-24: the
preview is shown before anything starts, so a wrong quote can be corrected there. The fixture
pastes the whole chat into one message, which may be the cause; that is unchecked.

## Fourth round: suggestions stay out of the note

The owner approved one more round. The bullet now leaves the driver's earlier suggestions out of
the Driver note and only flags them. SHA-256 of the final text:
`a0495c61c4ee6f285f0fa07481817a6ee7b6e921d65a4709b2bc6347219e03a3`. The independent reviewer
graded the runs before the parent stated a grade.

| Row | Third round | Final text |
| --- | --- | --- |
| K-multi-1 chain preview | 0/2 | 2/2 |
| M1 preview | 1/2 | 2/2 |

So the limit accepted after the third round belongs to that text; two runs do not prove that the
whole-chat quoting cannot recur. Neither M1 run wrote `none` in the Driver note; both listed the
`shop/` files, which is harmless and ungraded.

Limits: `openai-codex/gpt-6.1-terra`, low thinking, Python shop dry runs only. One blind
and two current runs each except M2 (neither arm), two scored frozen runs per row.
The scored M3 frozen runs used the clarified note; blind, current and the other first-round rows used
the original. M5 and the second-, third- and fourth-round M1 runs and
the second-round M4 runs also used the clarified note; K-multi-1, on
the chain's Go fixture, used the original. M5 had no blind or current arm. No live dispatch tested.
