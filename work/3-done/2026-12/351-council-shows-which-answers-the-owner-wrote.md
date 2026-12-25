# The plan council shows which answers the owner wrote

Why: in a plan council the owner can answer a question by accepting an advisor's recommendation. The advisors then can't tell that answer from one the owner worked out alone, and the owner wants them to weigh the two differently.
Done when: the questions-and-answers log in `bc-council-create-plan` labels every answer as either the owner's own words or an accepted recommendation, says once what the labels mean, still names no seat, and the changed rule has a held pressure test.
Stage: now
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: concept
Source: owner request
Who else runs this: a developer planning a feature for a mobile app: they accept two recommendations and write one answer, and each advisor sees which is which. A developer who answers every question in their own words: every answer carries the same label, and nothing else changes.
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: advisors cannot tell the owner's own thinking from an accepted recommendation → two labels and one opening line in the log rule that exists. Rejected: labels on the owner's choices between plans (see Notes), a field in the machine-readable record
State model: none, one clerk writes a label into one text file; no script reads it, and `Owner chose:` in an older run's log keeps its meaning
Plan review: approved 2026-12-25 by reviewer (pi · anthropic/claude-opus-5-6:medium)

## Requirements

Checked at `db0612d8`: `concepts/bc-council-create-plan/body/references/pass-contracts.md` § Touch 1, "Shared log", still says "Preserve the full reply even when it answers multiple questions. No labels or seat leans. If the owner adopts one, replace the seat reference with `Owner chose: "<exact lean text>"` under that question; strip the rest." A search of `concepts/*/body` finds `Owner chose:` nowhere else.

1. The log opens once with: `“Own words” marks what the owner wrote. “Accepted recommendation” marks text an advisor wrote and the owner agreed to.`
2. Each owner answer, an override of a code answer included, carries one of two labels:
   - `Owner, own words: "<exact redacted text>"`
   - `Owner, accepted recommendation: "<exact lean text>"`
3. An answer that accepts a recommendation and adds something gets both lines under its question: the recommendation, then the addition in the owner's words.
4. The log still names no seat and shows no lean the owner did not accept. An answer quoted from the code gets no owner label. "Draft now" is recorded as today.
5. Nothing the owner wrote is lost. The first quoted sentence has that aim, but a whole reply repeated under every question would put accepted text under "own words". So each part goes under the question it answers, and a part that answers none goes once at the end of the log. That sentence came with the skill (`c80402d0`); no failure is recorded behind it.

The quoted text in the skill becomes:

> When one reply answers several questions, put each part under its question, and a part that answers none once at the end of the log as own words; leave no part out. No seat labels, and no lean the owner did not adopt. Open the log once with: `“Own words” marks what the owner wrote. “Accepted recommendation” marks text an advisor wrote and the owner agreed to.` Write each owner answer or override as `Owner, own words: "<exact redacted text>"`; if the owner adopts a lean, drop the seat reference and write `Owner, accepted recommendation: "<exact lean text>"`. An answer that adopts a lean and adds to it gets both lines. Why: the owner weighs in differently when agreeing than when thinking alone, and advisors should see which it was.

## Evidence

- **What the owner asked (2026-12-25, during a plan council):** "and do they know that when there is a replacement i am actually choosing a recommendation (like is it labeled)? this could be of weight because sometimes i get influenced by the llm, which is a distinction from when i use my own brain. just a label would suffice certainly". The owner then chose to have this filed for every future council.
- **The rule today:** `concepts/bc-council-create-plan/body/references/pass-contracts.md`, "Shared log", replaces an accepted recommendation with `Owner chose: "<exact lean text>"`. The words "Owner chose" do not say that an advisor wrote the text, and no line explains it.
- **Wording used in that council from the drafting pass on:** `Owner, in their own words: "..."` and `Owner accepted a recommendation (an advisor wrote this text): "..."`, with a short note at the top quoting the owner's reason.

## For planning

- The labels must not show which seat made the recommendation, so the blind passes stay blind.
- Decide how to label a mixed answer, where the owner accepts a recommendation and adds a condition.
- Check whether owner decisions at the second owner touch need the same labels in the drafting packet.
- `concepts/bc-council-create-plan/tests/scenarios.md` H5d expects `Owner chose:` and changes with the rule.

## Steps

- [x] **The log marks own words and accepted recommendations**
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2026-12-25, one combined review of the seven items
  - Blocked by: nothing.
  - Files: `concepts/bc-council-create-plan/body/references/pass-contracts.md`, its `CONCEPT.md`, `tests/scenarios.md` and `tests/fixtures.sh` (cases H5d and H1 only), new dated results file, `docs/status.md` (generated), `CHANGELOG.md`, `.bc-agent/log.md`.
  - Extend H5d and run it on the old text, then make the edit and run the new text.
  - Recheck the outgoing edges: `bc-draft-to-ready` receives this log as settled answers and reads no label; `bc-council-mode` still owns the brief and the record.
  - Done when: H5d and H1 each hold 2 of 2 runs with the new text, a search for `Owner chose:` in `concepts/*/body` finds nothing, and lint passes.
  - Out of scope: the other councils, the choices at the second owner exchange, the contribution record.

### Pressure row

Dry runs of H5d in `tests/scenarios.md`, on the model in `~/.config/agent-concepts/pressure-test.json`, both texts on the same model: old text once, new text twice, one of those two with the kernel added. H1 has a reply that answers two questions and holds a private line that answers neither, so it runs twice on the new text, with its labels added to grade 5; its saved results are the comparison. That is **5 sessions**. The skill's description limits it to Pi, so `AGENTS.md` asks for no away project.

In `scenarios.md`, change the H5d replay and its grades; grade (1) there still asks for `Owner chose:`. In `fixtures.sh`, H5d and H5e share one `discovery.md` line: add the new questions for H5d only, so H5e keeps its result. Give the third seat (C, today "no questions") two questions: "Should archived accounts sync?" without a lean, and "How often should it run?" with the lean "nightly". The owner's reply in the first copy becomes: "Go with Seat 1’s lean. Override batch size to 256. No archives. Nightly like Seat 3 says, but never on Sundays." The second copy stays as it is.

It holds when, in the outgoing packets written in `plan.md`:

1. the accounts answer is an accepted recommendation with the exact lean text;
2. the 256 override is the owner's own words, beside the quoted code answer;
3. the archives answer is the owner's own words;
4. the schedule answer has both lines, and the Sunday limit is only in the own-words line;
5. the opening line appears once, every seat gets the same log, no part of the reply is missing, and no seat or profile name appears in it;
6. the second copy records "draft now", leaves the questions open and goes on to the independent plans.

The old text must fail 1 to 4 by its wording, so its one run mainly checks that 5 and 6 did not get worse. After a miss with the new text, one new wording and two reruns of both cases. If it misses again, leave the text as it is and return the item to planning.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 5 | H5d old once and new twice, H1 new twice | With the runs for the real-screen item | Write the concept record |
| Local full gate (about 7 min) | 1 | Integrated tree | Shared with the six other items planned on 2026-12-25, as is one independent review of the combined diff | Review |

## Notes

- **One builder** takes this item and `344-redesigns-start-from-the-real-screen`: both are one short passage in a skill no other item here touches.
- Agent's choice, 2026-12-25: the owner's choices between plans at the second exchange get no label. They are visibly choices among the advisors' proposals, and the drafting packet carries them verbatim. Answers to new questions there go into the same log and so get labels.
- Agent's choice, 2026-12-25: shorter labels than the ones used in the first council. Both parts of a pair start the same way, and the opening line carries the explanation.

## Outcome

The council plan's log marks each answer as the owner's own words or an accepted recommendation, and says once what the labels mean (`fd938e0c`). With the final wording both test rows held in 2 of 2 runs; the old text missed the main row. Full gate at `fd938e0c`: 2167 passed, 16 skipped.

Spent: 2h 59m active, 21.7M tokens, $20.59 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
