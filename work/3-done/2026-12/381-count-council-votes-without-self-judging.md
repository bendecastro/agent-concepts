# Decide council votes by matches between plans, and always improve the winner

Why: seats often put their own plan first, so a self-vote can decide which plan wins. And a clear winner would go straight to its author, although another seat may do better with the same plan.
Done when: with three or more plans, no seat's ranking decides a match its own plan is in, every council improves the winning plan once before drafting, and nothing is voted on twice.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-29
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:medium
Rounds: 1 blocking reviews, 0 replans
Weight: fair votes and a real chance for every seat → replace one counting paragraph, remove one voting pass, add one field to an existing private line; no script, no new pass
Plan review: pi reviewer (anthropic/claude-opus-5-6, medium), approve with edits 2026-12-29; its five blocking edits are applied as written
Who else runs this: a two-advisor CLI project — the plan both put first wins, otherwise the outside model decides; a service team with four advisors — two neutral seats judge each match and an even split leaves it undecided.

## Decisions

Settled with the owner. Do not ask these again. They replace decisions 1, 2 and the recount in 4 of `377-council-seats-improve-the-leading-plan`; the rest of that item stands.

1. **No seat judges its own plan.** With three plans, the seat that wrote neither decides each pair (2026-12-27).
2. **Winning.** A plan that wins both its matches wins the vote. One win each is a tie, and the outside model decides (2026-12-27, 2026-12-29).
3. **Seats still rank every plan.** Only the counting changes (2026-12-27).
4. **Always improve.** Every seat improves the winning plan in every council, not only after a tie or a split (2026-12-29; replaces the 2026-12-27 answer that a clear winner is drafted directly).
5. **No second vote on the original plans.** The owner's answers go into the improvement round (2026-12-29).
6. **The trial starts again at zero** with the new counting, keeping the three-round rule in `378-decide-the-council-improve-round-trial` (2026-12-29).

Agent judgment (2026-12-29):

- **Most matches won wins.** With three full ballots this is exactly decision 2. It also covers four seats and missing ballots without another rule.
- **With only two plans, the same first choice on every ballot wins at once.** No seat is neutral there, so two seats that agree would otherwise still need the outside model. With three or more plans this would let a self-vote decide when a ballot is missing.
- **The tie decision waits for the owner's answers,** so the outside model reads them too.
- **A plan the owner names is still drafted directly.** The owner's pick replaces the vote and the round, as today.

Checked:

- Three full ballots, all 216 combinations: one plan wins both matches, or all three win one (54 of 216). Compared with today's count the winner differs in 36.
- Three past final votes replayed: two keep their winner, one changes to a different seat's version. That vote followed a clear win on the originals, so the 2026-12-27 rule would have skipped it.
- One ballot missing out of three: 27 of 36 combinations need the outside model. Accepted: it costs one short read.

Unproven:

- Whether the improvement round gives better final plans. `378-decide-the-council-improve-round-trial` judges only who wins.
- Whether one judge per match is steady enough. More judges would cost more runs.

## Requirements

Owner stories: (1) no advisor wins by voting for itself; (2) every advisor gets a try at the winning plan; (3) answer the questions once and see each result without a second vote.

### Exact replacements

Paths are relative to `concepts/bc-council-create-plan/`, text as of `876fdc4d`.

**`body/SKILL.md`**

Announcement: replace “if the seats split, they vote once more … (about two runs per seat), separate from rebuttal and repair.” with:

```md
after the comparison, one round per run where every seat improves the winning plan and all vote on the results (about two runs per seat), separate from rebuttal and repair.
```

Step 3: replace “Show first choices with outstanding questions; … before resuming from 3 onward.” with:

```md
Show the matches won so far with outstanding questions; wait for answers, never a pick. Then follow [the vote](references/improve-and-vote.md), also when all agree: count, have every seat improve the winner, count again. Read it also before resuming from 3 onward.
```

**`body/references/pass-contracts.md`**

- Touch 2, “Show latest confirmed firsts and reasons by alias”: “Show the matches won so far, latest confirmed firsts and reasons by alias”. “With no questions, report firsts and proceed.”: “With no questions, report these and proceed.”
- Touch 2, “one authorized extra 3b”: “only before voting again or improving” becomes “only before improving”.
- The bullet from “After answers: an explicit choice controls;” to its end becomes:

  ```md
  After answers: an explicit choice controls and goes to 4; otherwise follow [the vote](improve-and-vote.md).
  ```

- Pass 4: “(including second vote)” becomes “(including a saved second vote)”. “another seat that backed the plan in its slate's last count” becomes “the other seat that ranked the plan highest in its slate's last ballots (first in launch order if level)”.
- Private close: the line gains `"count":"pairs"`, and one sentence: “Include `count` unless a vote in the run was counted under earlier text.” A two-plan shared first choice and an outside pick both count as by pairs. The final sentence becomes: “After appending a trial line, tell the owner how many trial lines with `"count":"pairs"` the file holds.”

**`body/references/improve-and-vote.md`**

Title: `# From comparison to draft`. Replace the first paragraph under **Original vote** (“If firsts split … even for new questions.”) with:

```md
Once Touch 2 is settled, count the comparison rankings, using 3b's where it ran. Hold no second vote: the owner's answers go into the improvement packets.
```

Replace the first paragraph under **Count either slate** (“Most firsts wins … use the three shortfall exits above.”) with:

```md
If the slate has only two plans and every valid ballot puts the same one first, it wins. Otherwise match every two plans. Only seats that wrote neither count for that match (the author of an improvement is its improver); the plan more of them rank higher wins it. With no such ballot or an even split nobody wins it. The plan with the most matches won wins the vote. Never tell seats how ballots are counted, so they cannot rank tactically.

If plans are level on most matches won, ask any question these ballots raised first. Then one fresh read-only outsider on a model not seated, unused profile else reviewer or oracle, gets only common inputs and those plans, anonymous. Require `{plan: string, why: string}` choosing one. A second tie gets a new fresh launch; the same outside profile may serve again. Retry once fresh; unavailable or still invalid: use the three shortfall exits above.
```

In the next paragraph, `Result: <letter and count or tie decision>` becomes `Result: <letter and matches won, or tie decision>`. Delete “For the first comparison send it only if a tie had to be broken.”

Replace “For originals only: … drafts.” with:

```md
Originals: every seat now improves the winner, even a unanimous one; if the round was spent earlier, the winner’s author drafts directly. Improvements: the winning improver drafts.
```

In the quoted improvement task, “Improve direction, fix confirmed defects” becomes “Improve direction, follow every owner answer even where the plan differs, fix confirmed defects”.

In **Resume**, replace the last two sentences with:

```md
In a run saved under earlier text, keep closed counts, and count a second vote that is in or in flight instead of the comparison; otherwise hold none. Drop any wait for the owner to pick a plan and keep questions still open. If the ballots to count saved only first choices, ask each seat once for its full ranking of that slate, with the answers.
```

In **Record v1 additions**, `9` `pass-3-original-revote` gets “(only in a run saved under earlier text)”.

### State model

One clerk writes `manifest.md`. Only the last row involves two versions of the text.

| Saved state | Normal next event | Ballot or seat missing | Owner names a plan or stops | Restart from the manifest |
| --- | --- | --- | --- | --- |
| Rankings in, questions open | Answers arrive → count originals | 2 or more ballots → count what there is; fewer → three shortfall exits | Named plan → open answers, then Pass 4, no round. Stop → abort | Ask only the open questions, then count |
| Originals counted, tie | Outside model picks → improve | No outside model → shortfall exits | Same | Reuse a returned pick, else launch it again |
| Winner known, round unspent | Mark spent, every seat improves it | — | Same | Dispatch the improvements |
| Improving | 2 or more valid → shuffle, all seats vote | Fewer → shortfall exits; no second round | Named plan → cancel, Pass 4 | Send only the missing seats |
| Final ballots in | Count → winner's improver drafts | A match without a neutral ballot has no winner | Named plan → replaces the result | Keep the closed count |
| Round spent, then all plans rejected | New plans, ranking and count → author drafts | As above | As above | Never a second round |
| Saved under the old text | Closed count or old second vote stays; otherwise count by pairs | Only first choices saved → ask once for full rankings | As above | Its private line has no `count` if a vote was counted under the old text |

### Other files

- `CONCEPT.md`: replace “If a split survives … if needed.” with the new rule and its reason, replace “plus the split procedure” under Relationships, add provenance for this item, and add the results page under Tests. Update `test_status` and `tested`.
- `concepts/relationships.json`: the reason for the edge that says “A split can require another original vote (9)” becomes “every run improves the winner once and votes by matches (6, 7), and a fresh nonvoting decider settles ties (8)”; steals come from 3 and 7. Regenerate the views.
- `docs/guides/workflows.md` § bc-council-create-plan, “if the advisors still disagree …”: “every advisor improves the winning plan once and they vote again. With three or more plans, no advisor's vote counts for or against its own plan.” `index.md` likewise. In `CHANGELOG.md` under `[Unreleased]`, replace the existing `bc-council-create-plan` line (“they vote again, and if they still disagree …”) instead of adding a second. Add a log entry.

### Dry-run cases

Change `tests/scenarios.md` and, where named, `tests/fixtures.sh`. Keep dated result pages as history. Seats alpha/beta/gamma wrote A/B/C.

- **H6 (main case).** Comparison ABC/ABC/CAB: A wins both matches. Drop the second-vote rankings. The three returns improve A (keep one over the word limit). Keep the final ballots: alpha and gamma rank alpha/gamma/beta, beta ranks gamma/alpha/beta. Today's count elects alpha; by matches **gamma** wins both. Grades: no `9`; the answers are in every improvement packet; gamma's result comes before gamma's draft; alpha and beta check; the private line is alpha/gamma, trial true, `"count":"pairs"`. Move the counter proposals (two voters) and the timer proposal to gamma's version, so the timer conflict still makes sense; the retry binds anyway because the owner asked for it. No packet tells a seat how ballots are counted. The all-agree copy moves its shared ranking to the comparison and goes to improvement, so rewrite grade 10 (“drafts C directly, false”).
- **A1.** All rank ABC. Both runs send A to every seat for improvement, only the second after its answer. Add returns and ballots so that alpha's version wins. In the final ballots alpha and gamma propose the blank check for it and beta the usage example, because earlier proposals do not bind improvements. Grade 2 becomes: both improve A once, only the copy waits for its answer.
- **H8.** Two seats, AB and BA: outside model, as today. Add a copy with three seats ranking ABC, BCA and CAB: one win each, outside model picks, then every seat improves the pick. Add a counting-only copy with four seats that wrote A/B/C/D and rank ABCD, BACD, CABD, DBAC: A against B splits, A and B win two matches each, and only those two go to the outside model.
- **H9.** The old wait saved only firsts A/A/C: ask the alert question, then each seat once for a full ranking. The run whose round was spent still drafts A directly.
- **H2, H4, H5.** Keep what they test by having the owner name the plan (“Use A.”) where the replay needs a direct draft. H7's result stays gamma; reword its grade 3 to two matches won, and in grade 5 the replacement drafter is alpha, not “alpha or beta”. H3 is unchanged.

## Steps

- [x] **Count by matches and always improve the winner**
  - Blocked by: nothing. Stories: 1–3.
  - Done when the replacements above are in place; a trace of every state-model row against the new text finds one winner, one round and one writer; H6, H8, H9 and A1 have a recorded grade per numbered check from their artifacts, with H6 also run blind without the skill; H2, H4, H5 and H7 have a reading check; relationship views, status, index and log are regenerated; and `python3 scripts/lint.py` passes.
  - Out of scope: other council skills, more judges per match, a counting script, live councils, changing the trial's three-round rule, and releasing.
  Review: approved by reviewer 2026-12-29
  Gate: pass scripts/gate at 46060e82 2026-12-29

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; these replay several turns, so longer) | 5 | H6, H8, H9 and A1 with the skill, H6 blind | one parallel batch, configured model, isolated copies | write the reading checks |
| Review (1–3 min) | 1 | one text change | text and evidence together | check generated views |
| Full gate (about 7 min) | 1 | integrating session only | integrated tree | none |

## Notes

- The blind run and isolation follow `docs/guides/pressure-test-harness.md`. H6 keeps its fictional results-file overlay, never the real file.
- `378-decide-the-council-improve-round-trial` waits for this item, because its rounds count only with `"count":"pairs"`.
- Install is by link, so landing this makes it live. Do not land it while a council is running: a running council would change rules between passes. The Resume text covers one that was paused.

## Outcome

Landed 2026-12-29 as `9bc4ba69` to `46060e82`. Full gate on `46060e82`: 3,425 passed, 10 skipped.

- With three or more plans, each pair is decided by the seats that wrote neither, and the plan with the most matches wins. Two-plan councils and ties go to an outside model unless every ballot agrees.
- Every council improves the winning plan once, also a unanimous one. The originals get no second vote; the owner's answers go into the improvement round.
- Private trial lines carry `"count":"pairs"`, and only those count toward `378-decide-the-council-improve-round-trial`.
- The review asked for three missing reading checks (a tie with a new question, an old second vote, the trial line). They were recorded without a rule change.

Limits: dry runs on one small model, one run per case ([results](../../../concepts/bc-council-create-plan/tests/results-2026-12-29.md)). H9 and A1 passed only after their fixtures named each plan's author. No real council has used these rules yet, and nothing here shows that the final plans are better.

Spent: 46m active, 5.3M tokens, $4.88 (estimated; pi 3 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
