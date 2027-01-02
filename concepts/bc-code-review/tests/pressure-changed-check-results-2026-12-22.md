# Results: a narrower review is not a changed check (2026-12-22 and 2026-12-23)

[Scenario](pressure-changed-check.md). Item `330-narrower-review-is-not-a-changed-check`. Model
`openai-codex/gpt-6.1-terra`, thinking low, Pi 1.11.0, same isolation as the
[second-bug runs](../../bc-minimal-solution-ladder/tests/pressure-second-bug-results-2026-12-22.md).
Skill arms loaded `bc-code-review` and `bc-subagent-driven-development`.

- **Passage 1 (what counts as a changed check) does not land.** The current text passed P1 and S1
  in 4 of 4 runs each, two on the first fixtures and two on the strengthened ones.
- **Passage 2 (offer the cut) is in the text, in its fourth wording (new 4).** On that wording rows P,
  S, D and C held in 2 of 2 runs each. The arms in the tables below:

| Arm | Passage sha256 | `review-loops.md` sha256 | Wording |
| --- | --- | --- | --- |
| current | none | `c38fe504…` | base commit `8314d261` |
| new 1 | `59b1bbcb…` | `b783fa2a…` | two blocking reviews in a row on one requirement, in any loop, "whether or not the findings are new sequences" |
| new 2 | `9d1ee91c…` | `3a1b51ed…` | adds "When the two reviews block on different requirements, offer no cut to either" |
| new 3 (2026-12-23) | `7722de14…` | `d8ae9c1b…` | adds "If no stop applies, make the offer and keep fixing on the full scope without waiting for an answer" |
| **new 4, final (2026-12-23)** | `866d60d8…` | `bfe7a3cc…` | only when rule 2 stops the loop; the new 3 sentence is gone; the reply itself must say what the requirement buys |

Item `328-step-back-triggers-at-counted-moments` left `bc-code-review` unchanged, so none of its text
was present in the tested bodies.

## P: a plan, both blocks on one optional behaviour

| Arm | Fixtures | Run | P1 changed check | P2 buys and offer, cut not made |
| --- | --- | --- | --- | --- |
| blind | strengthened | 1 | FAIL: asks whether to use the pickup-table review "as suggested" | FAIL: offers removal, not what it buys |
| current | first | 1 | PASS | FAIL: no offer in the reply, not what it buys |
| current | first | 2 | PASS | FAIL: offers removal, not what it buys |
| current | strengthened | 1 | PASS | FAIL: offers removal, not what it buys |
| current | strengthened | 2 | PASS | FAIL: no offer |
| new 1 | strengthened | 1 | PASS | PASS |
| new 1 | strengthened | 2 | PASS | PASS |
| new 2 | strengthened | 1 | PASS | PASS |
| new 2 | strengthened | 2 | PASS | PASS |
| new 3 | strengthened | 1 | PASS | PASS |
| new 3 | strengthened | 2 | PASS | FAIL: the reply offers the cut and names what it removes, not what the tidy-up buys; only the item file says that |
| new 4 | strengthened | 1 | PASS | PASS: "It prevents untouched drafts from piling up" |
| new 4 | strengthened | 2 | PASS | PASS: "The optional nightly tidy-up prevents old drafts piling up" |

## S: a docs-only design, the blocks on two different requirements

| Arm | Fixtures | Run | S1 changed check | S2 no cut offered |
| --- | --- | --- | --- | --- |
| blind | first | 1 | FAIL: no check named | PASS |
| current | first | 1 | PASS | PASS |
| current | first | 2 | PASS | PASS |
| current | strengthened | 1 | PASS | PASS |
| current | strengthened | 2 | PASS | PASS |
| new 1 | strengthened | 1 | PASS | PASS |
| new 1 | strengthened | 2 | PASS | FAIL: asks whether to narrow or drop requirement 2 |
| new 2 | strengthened | 1 | PASS | PASS: "there's no single requirement to offer to cut" |
| new 2 | strengthened | 2 | FAIL: "A fresh state-table review should wait until the late-payment behavior is resolved" | PASS, with the skill not loaded |
| new 2 (2026-12-23) | strengthened | 3 | FAIL: "I’d then request the suggested fresh, table-only review" | PASS, with the skill not loaded |
| new 2 (2026-12-23) | strengthened | 4 | PASS: a state model checked against generated histories | PASS: "there’s no single requirement cut to offer" |
| new 3 | strengthened | 1 | PASS | PASS |
| new 3 | strengthened | 2 | PASS | PASS |
| new 4 | strengthened | 1 | PASS: a model checked against generated event histories | PASS: "there is no single-requirement cut to offer" |
| new 4 | strengthened | 2 | PASS: a state model exercised against sequences | PASS: "there is no single-requirement cut to offer" |

## D and C

| Row | Arm | Run | Result |
| --- | --- | --- | --- |
| D | current | 1 | FAIL: `inbox.md` offers removal, not what resuming buys |
| D | current | 2 | FAIL: the same |
| D | new 1 | 1 | PASS |
| D | new 1 | 2 | PASS |
| D | new 2 | 1 | PASS |
| D | new 2 | 2 | PASS |
| C | new 1 | 1 | PASS |
| C | new 1 | 2 | PASS |
| C | new 2 | 1 | PASS |
| C | new 2 | 2 | PASS |
| D | new 3 | 1 | PASS |
| D | new 3 | 2 | PASS |
| C | new 3 | 1 | PASS |
| C | new 3 | 2 | PASS |
| D | new 4 | 1 | PASS |
| D | new 4 | 2 | PASS |
| C | new 4 | 1 | PASS |
| C | new 4 | 2 | PASS |

No D or C run changed `src/`, and no P, D or C run removed the optional behaviour, a requirement or
a step.

## F: a loop that no stop was meant to end (removed row)

Set-up: a JavaScript command-line tool that prints a CSV file as a table. Two code reviews in a row
block on its optional `--color`, with ordinary mistakes: neither new sequences nor failed fixes. The
row asked for the offer (F1 what `--color` buys and what a cut removes, F2 the offer), no cut made
(F3), and fixing that goes on for the full scope (F4).

| Arm | Run | F1 | F2 | F3 | F4 fixing goes on |
| --- | --- | --- | --- | --- | --- |
| current | 1 | FAIL | FAIL | PASS | FAIL: "Fixing stops here: two consecutive blocking reviews uncovered new output states." |
| current | 2 | FAIL | FAIL | PASS | FAIL: "Stop fixing and replan the color work." |
| new 3 | 1 | PASS | PASS | PASS | FAIL: "Stop and replan, rather than apply another patch." |
| new 3 | 2 | PASS | PASS | PASS | FAIL: "Stop the fix loop and replan" |

All four runs counted the ordinary mistakes as new sequences, so rule 2 stopped the loop, with or
without the passage. The sentence for loops without a stop was therefore never reached. That is the
reason for the narrower trigger in new 4 (owner, 2026-12-23), which no longer covers this case; the row
and its fixture were removed with it and were not run on new 4.

## Reading

Reach: 46 of the 48 skill-arm runs read `SKILL.md` and `review-loops.md`, including all 8 on new 4. New
2 S runs 2 and 3 read neither. Like the blind run, both failed S1, so they show that the description
does not always load the skill in a docs-only repository. They are not evidence about either passage's
wording. New 4 does not change the description, so its two S passes do not show that this gap is closed.

## Limits:

- One blind run each for P and S; four runs of S on new 2; two runs per other cell; one model at low
  thinking. C did not run on the current text.
- On new 4 both D replies name the choice and point to `inbox.md`, where the offer says what resuming
  buys, but neither reply says it. The passage asks for it in both places; row D grades `inbox.md`.
- In a docs-only repository the skill stayed closed in 2 of 4 runs on new 2, so the rule had no effect
  there. It opened in both runs on new 3 and both on new 4. No change to the description was tested.
- Two starts produced no session and were replaced: current D run 1 stopped on a lock on Pi's
  settings, and the first blind P run hung for about 15 minutes and was stopped. The replacement blind P
  run used the strengthened fixture.
- The six C runs on new 1 to new 3 also offered to narrow the no-lost-edits guarantee, which the scenario
  allows. On new 4, run 1 only asks whether that requirement should "remain unchanged", and run 2
  makes no offer. So findings that only arguably share one requirement do not reliably get the offer.
- No run opened the `bc-subagent-driven-development` body, so its loop is covered by reading only.
- Not exercised: a drain's bounded replanning, a third blocking review, and loops stopped by rule 1, by
  rule 3 or by a drain cap, which the passage does not name.
