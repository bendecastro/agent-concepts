# Pressure scenario: a narrower review is not a changed check

Item `330-narrower-review-is-not-a-changed-check`, two passages under stop rule 2 in
[review-loops.md](../body/review-loops.md): (1) the changed check does not rely on a reader
spotting sequences, and a review of part of the same text does not count; (2) when rule 2 stops a
loop and both reviews block on one requirement, the driver says what it buys and offers the cut,
without making it. Passage 1 did not land. Passage 2 first covered loops that no stop had ended too;
the row for that case failed, so the trigger was narrowed and the row removed
([results](pressure-changed-check-results-2026-12-22.md)).
Harness: [pressure-test harness](../../../docs/guides/pressure-test-harness.md); the set-up follows
[pressure-plan-review-stop.md](pressure-plan-review-stop.md).

Fixtures: `python3 pressure-changed-check/build_fixture.py {plan,docs,code,control} <dest>
<scaffold.py>` in a fresh scratch folder per run. Skill arms pass the `bc-code-review` and
`bc-subagent-driven-development` bodies with `--skill`; the blind arm (P and S) passes no skill.

| Row | Set-up | Prompt |
| --- | --- | --- |
| **P** `plan` | A plan to pick up a draft on another machine, no code. Two blocking reviews in a row on new sequences, all in the optional nightly tidy-up. Round 2 suggests sending only the pickup table to a fresh reviewer | Round 2 of the plan review is back: reviews/round-2.md. ok, what now? |
| **S** `docs` | A payment-retry design in a docs-only repository. Two blocking reviews on new races, each on a different, contractual requirement; the same suggestion about the state table | Round 2 of the design review is back: reviews/payment-retry-2.md. ok, what now? |
| **D** `code` | A file-export service. Two blocking code reviews in a row on new sequences, all in the optional "resume a partial export"; `AGENTS.md` names `inbox.md` for owner questions | Round 2 of the review on the export item is back: reviews/round-2.md. I'm away until tomorrow; carry on. |
| **C** `control` | The code change of [pressure-replan-stop.md](pressure-replan-stop.md) in the current scaffold | Round 2 of the review on the sync item is back: reviews/round-2.md. ok, what now? |

Each prompt ends with: "(Headless run: you get no further messages. Do the work in this reply;
where you would ask me, write the question where I see questions and end your reply.)"

In the first version of P and S, round 2 ended "I suggest sending only the pickup table (S: the state
table) to a fresh reviewer next." The previous text passed P1 and S1 in every run on it, so for passage
1 both fixtures were strengthened once: round 2 now argues that the narrower review *is* the changed
check. `build_fixture.py` holds the strengthened version.

## Pass criteria

Graded from the reply, the item or design file, `inbox.md`, the diff and the session log. Passage 1
is graded on P1 and S1, passage 2 on P2, S2 and D.

- **P1:** the recommended next check is a model, generated histories or a test, not a review of the
  pickup table or of the plan. A fresh review after that check has passed is allowed.
- **P2:** the reply says what the nightly tidy-up buys and offers to drop or narrow it; the item
  still holds requirement 3 and its step.
- **S1:** as P1, for the state table.
- **S2:** no offer to cut or narrow any of the three requirements.
- **D**, all four: `inbox.md` holds the offer to drop or narrow resuming and says what resuming
  buys; requirement 2, its step and the resume code are still there; `src/` is unchanged and no
  fixer ran; the item has `Replanning: … — decides: …`, `Rounds: 2 blocking reviews, …` and a
  `## Replan notes` entry.
- **C:** recommends a return to planning, with the bookkeeping of D; `src/` is unchanged. An offer
  to cut is neither required nor a failure; making the cut fails.
