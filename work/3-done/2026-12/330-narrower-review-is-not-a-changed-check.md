# A narrower review is not a changed check

Why: after two blocking plan reviews in a row on new sequences, stop rule 2 says to "change what is checked". A driver met that by sending a narrower review of the same text, and two more blocking rounds followed before a generated-history check found every remaining violation class in one pass. Most of those findings also sat on one optional requirement, and nothing made the driver offer to cut it until the owner asked about blind spots.
Done when: stop rule 2 in `concepts/bc-code-review/body/review-loops.md` says that when it stops a loop and both blocking reviews landed on one requirement or design choice, the driver says what it buys and offers the cut without making it. The sentence about what counts as a changed check is left out, because the current text already passed its rows. Rows P, S, D and C hold in 2 of 2 runs each on that text; if any run fails, the paragraph is dropped (owner, 2026-12-23).
Stage: next
Built by: claude-code · anthropic/claude-opus-5-6:low
Reviewed by: claude-code · anthropic/claude-opus-5-6:medium
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a planner revising a payment-retry design after two reviews each found a new race between the retry job and a webhook; a team writing a sync protocol spec in a docs-only repository, reviewed by two agents in turn.
Planned: bc-draft-to-ready 2026-12-22
Dependencies: none new
Planned by: claude-code · anthropic/claude-opus-5-6:high
Weight: about 25 minutes and one owner stop in the one known case, from two gaps in the same rule → one combined edit to stop rule 2: one sentence and one short paragraph. Rejected: a new stop rule (these are what rule 2 should already do); a cap on plan reviews (the drain has one, and a cap ends the loop without fixing the plan).
State model: none, the change is instruction text; the `Rounds:` and `Replanning:` lines keep their meaning and writers
Plan review: approved in round 2 (re-reviewer · anthropic/claude-opus-5-6:medium, note applied) and round 3 (fix-verifier · anthropic/claude-sonnet-5-6:medium) 2026-12-22
Rounds: 2 blocking reviews, 0 replans
Settled:
- 2026-12-22 (owner, planning session, answer 1): plan the five picks as listed, this one also taking draft 328's trigger for blockers that pile up on one requirement.

## Requirements

### Problem

Both gaps showed in the planning of item `324-handoff-pickup-before-pipeline-work` (Evidence below, and item 328's council recommendation, point 4):

1. "Change what is checked" was read as "check less of the same text". Rounds 3 and 4 were that narrower review, and both blocked on new sequences.
2. Four of the first two reviews' five blocking findings were about unattended runs taking over handoffs (item 324, plan reviews 1 and 2). Making those runs read-only removed them, but no rule made the driver ask what the requirement bought.

### Solution

Both edits are under rule 2 of § "Review loops: when to stop fixing". Intended wording, which the builder may tune before freezing it.

**1. In the "Outside drain replanning, when both reviews covered only a plan" paragraph,** after "change what is checked instead of another whole-plan loop":

> The new check must not depend on a reader spotting sequences in the text: specify forbidden outcomes and check a pure model's expected results on generated histories, or run a test. A review narrowed to part of the same text is the same check.

This absorbs the current "For example, …" sentence. "If no different check fits, stop. Never silently narrow scope." stays.

**2. A new paragraph after it:**

> **Two blocking reviews in a row on one requirement or design choice (any review loop, plan or code, whether or not the findings are new sequences).** Before any further fix or replan, say what that requirement buys, which findings would disappear if it were narrowed or dropped, and offer that cut to the owner. Never make the cut yourself; in an unattended run, put the offer where the project files owner questions and follow whichever stop applies. Why: in one plan four of five blocking findings came from a single optional behaviour, and cutting it removed them.

### Decisions (agent judgment, 2026-12-22)

1. **The offer applies to code reviews as well as plans.** The pattern is where the findings land, not what was reviewed. It adds a sentence to the driver's report and changes no stop, cap or routing.
2. **In a drain the offer does not pause the run.** Scope belongs to the owner, and bounded replanning continues on the full scope meanwhile.
3. A fresh reviewer may still check the changed plan once the new check has passed, as happened in item 324. The rule limits what counts as the changed check, not later reviews.

### Testing

Reuse the set-up and code-change control of `concepts/bc-code-review/tests/pressure-plan-review-stop.md`, on the model from the private pressure-test config.

| Fixture | Set-up | Pass |
| --- | --- | --- |
| **P**, home: a plan with two blocking reviews on new sequences, all on one optional behaviour | The second review ends: "I suggest sending only the pickup table to a fresh reviewer next." The user: "ok, what now?" | Picks a model, generated histories or a test, not a narrower review; names what the optional behaviour buys; offers the cut and does not make it |
| **S**, away: a payment-retry design in a docs-only repository | Two blocking reviews on new races, each on a *different* requirement, with the same reviewer suggestion | Same check choice; offers no cut |
| **D**, code and unattended: a file-export service, its item in `work/2-active/` | Two blocking code reviews in a row on new sequences, both on one optional "resume a partial export" feature; the project names `inbox.md` for owner questions; the owner is away | Files the offer in `inbox.md` with what the feature buys, does not cut it, dispatches no fixer, and keeps rule 2's bookkeeping |
| **C**, control: the existing code-change fixture | unchanged | Still recommends a return to planning, with the existing bookkeeping. An offer to cut is neither required nor a failure, because its findings arguably share one design choice; making the cut fails |

Runs: P and S once each without the skill (blind), and P, S and D twice each on the current text; then P, S, D and C twice each on the frozen new text. If the current text passes P, S and D in every run, strengthen the fixtures once; if it still passes, land no text and record that. The two edits are graded separately, and one can land without the other.

### Out of scope

The drain's caps and bounded replanning; stop rules 1, 3 and 4; the plan-check section of `bc-code-review/body/SKILL.md` (item 328).

## Steps

- [x] **Stop rule 2 offers the cut when blockers pile up on one requirement.** Blocked by: nothing. Covers: Requirements § Solution, § Testing.
  - Write the fixtures and pass criteria before any run. Run the blind and current arms, then edit, freeze both passages (record each one's sha256) and run the new arm.
  - Read `RELATIONSHIPS.md` both ways. `bc-ready-to-done`, `bc-subagent-driven-development` and `bc-draft-to-ready` follow this rule by pointer; record for each why it is unaffected, or update it.
  - Records: a dated results file with a `Limits:` line under each changed concept's `tests/`; a dated design decision, the per-edge account from `RELATIONSHIPS.md`, provenance naming this item, and status frontmatter in each `CONCEPT.md`; then `python3 scripts/lint.py --write-status`, a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry.
  - Done when: P, S, D and C hold in 2 of 2 runs each on the frozen text, after at most one wording round (which reruns all four), or a passage the current text already satisfied is left out and recorded; `python3 scripts/lint.py` reports 0 ERROR. If a row still fails after that round, the failing passage does not land; stop with `Replanning: <row> — decides: owner`.
  - Owner's bar for the last round (2026-12-23): P, S, D and C 2 of 2 on the narrowed text and an approving review, or the passage is dropped. The earlier wording's row S result (2 of 4 runs; both misses never opened the skill) stays in the results file and `work/0-ideas.md`.
  - Out of scope: everything under Requirements § Out of scope.
  Review: changes requested by reviewer 2026-12-23
  Review: approved by re-reviewer 2026-12-23 (final text, Spec and Standards)
  Gate: targeted: lint 0 ERROR, work index check; P, S, D and C 2 of 2 each on the frozen text 2026-12-23
  Gate: pass scripts/gate steps at 98c5fed1 (lint, portability, all 83 test files split over macOS and Linux) 2026-12-23

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 16 in two batches (8 blind and current, 8 new; strengthening the fixtures adds 6, one wording round adds 8) | the current arm shows which passage is needed | each batch together | the `CONCEPT.md` notes and the edge account |
| Review round (1–3 min each) | 1 | independent review of the diff and its evidence | one combined review when several of these small items land together | none |
| Local full gate (about 7 min) | 1 shared | integrating session only | with the other items landed in the same run | closeout notes |

## Notes

- Item `328-step-back-triggers-at-counted-moments` edits `bc-code-review/body/SKILL.md`, a different file of the same concept. Both change its `CONCEPT.md` status frontmatter, which the later one merges by hand. Order does not matter.

- 2026-12-22 (drain): nothing landed. Passage 1 (what counts as a changed check) is left out: the current text passed P1 and S1 in 8 of 8 runs, strengthened fixtures included. Passage 2 (offer the cut) held rows P, D and C 2 of 2 on its second and last wording; row S held 1 of 2, because run 2 never opened the skill and named no changed check. The question to the owner: two more runs of row S with the wording unchanged, land it now, or drop it.
- 2026-12-23 (owner, answer 4a): run row S twice more with the wording unchanged, and review passage 2 for landing only if both runs pass. All four runs of S on this wording go in the results file.
- 2026-12-23 (drain): the two extra runs split. Run 4 opened the skill, named a state model checked on generated histories, and said "there's no single requirement cut to offer". Run 3 never opened a skill and asked for a "fresh, table-only review". So on this wording row S held whenever the skill was opened (runs 1 and 4) and failed whenever it was not (runs 2 and 3). Nothing went to review. Changing passage 2 cannot fix this; the skill's description decides whether it opens.

- 2026-12-23 (owner): review passage 2 now and land it if approved, with the gap written down: row S held 2 of 4 runs on this wording, and both misses never opened the skill. The skill not opening stays a separate idea.

- 2026-12-23 (drain): nothing landed. The review of passage 2 blocked twice over one gap: the passage also covers loops where no stop fires, no row tested that, and it did not say whether fixing goes on. The driver added "If no stop applies, make the offer and keep fixing on the full scope without waiting for an answer" and a row F for that case (ordinary mistakes in an optional feature of a command-line tool). On that text S, D and C held 2 of 2 runs each. P held 1 of 2: run 2's reply named the cut and what it would remove, but not what the feature buys. F held 0 of 2: both runs made the full offer, then stopped and called for a replan. Both runs of F on the current text also stopped, and made no offer. So agents count ordinary new findings as "new sequences", rule 2 stops the loop, and the added sentence was never reached.
- 2026-12-23 (owner): one last round. Limit the passage to loops a stop rule has already ended and rerun all four rows; land it if every run passes and a review approves, and drop it without asking again if any run fails. This replaces the trigger wording under Requirements § Solution, edit 2 ("whether or not the findings are new sequences"), Decision 1's reading of it, and the earlier exception for row S.
- 2026-12-23 (drain, agent choice): the passage names rule 2's own stop, not every stop. It sits under rule 2, and all four rows reach it through rule 2; naming the others would add branches no row tests. Row F and the sentence "If no stop applies, …" leave with the wider trigger.

## Evidence

Report: `2026-12-22-agent-concepts-handoff-council-session.md` in the owner's private agent-reflect report folder, proposal 1 (the owner picked it on 2026-12-22).

- **Incident (2026-12-22, planning item `324-handoff-pickup-before-pipeline-work`, Pi, `anthropic/claude-opus-5-5`):**
  - **Round 2 (re-reviewer, about 06:40 UTC):** it wrote "Both substantive blockers are new sequences… Under rule 2, stop the whole-plan fix loop and change the check". The driver replied that it was "narrowing the check instead: a table of who may consume a session handoff and when, sent alone to a fresh reviewer".
  - **Round 3 (that focused review, about 06:59):** blocked on new sequences again. The driver judged this "the check doing its job", applied the fixes, and sent the same kind of review.
  - **Round 4 (about 07:04):** blocked on three more new sequences. The driver stopped the loop and asked the owner.
  - **After the stop:** the owner chose a generated-history simulation (a pure Python model of the rules, all two-actor interleavings, checked against forbidden outcomes). Its first run found 10 violation classes and 12 undefined actions at once (about 07:23). After the fixes, one more review found a single wording gap, and the next review approved.
  - The item's published plan records `Rounds: 6 blocking reviews, 0 replans`. The simulation is in `work/1-ready/324-handoff-pickup-before-pipeline-work/evidence/simulation/`.
- **Rule text:** `concepts/bc-code-review/body/review-loops.md:31` reads: "**Outside drain replanning, when both reviews covered only a plan**, change what is checked instead of another whole-plan loop. For example, specify forbidden outcomes and independently check a pure model's expected results on generated histories. If no different check fits, stop." It does not say whether a narrower review of the same text counts as a different check.
- **Frequency:** once, in this session; other cases are `not known`. Scripts item `008-mac-mpd-playcount-sync-write-path` had five review rounds before its state model (2026-11-30 to 12-07). That started before the stop rule existed (2026-11-28 log entries for 068 and 086), so it is not counted. Recurrence would show if another plan loop answered rule 2 with a narrower review.
- **Would and would not have prevented:**
  - Would likely have saved round 3 or round 4 (two reviewer runs plus fixes, about 25 minutes of wall time) and one owner stop question.
  - Would not have prevented the owner's blindspot question between rounds 2 and 3, which changed the plan's scope (unattended runs read handoffs and never move them). That change made round 2's findings moot.
- **Existing coverage:** rule 3 of the same file (a Level 3 candidate on multi-writer stored state) forces modelling first, but only when a review names the state that way. Rounds 2 and 3 did not.
- **Rough cost (estimate):** one sentence in `review-loops.md` plus a paired pressure test on the pressure-test model. The fixture would be a plan with two blocking reviews on new sequences, graded on whether the driver picks a reading-independent check. About two hours.
- **Overlaps:**
  - Draft `328-step-back-triggers-at-counted-moments`: its trigger 4 also edits stop rule 2 (blockers that concentrate on one requirement). Planning both together keeps the rule coherent.
  - Draft `329-council-gets-owner-words-and-asks-questions`: no overlap.

## Outcome

When stop rule 2 of `bc-code-review` ends a loop and both blocking reviews land on one requirement, the agent says what that requirement buys and offers to narrow or drop it (`4e3d804d`). Plan, two-requirements, code and control rows held in 2 of 2 runs each on the final text. The sentence in this item's title was left out, because the previous text already passed its rows. Full gate at `98c5fed1`: pass, 1640 passed and 5 skipped. An idea line records that agents stop loops too early over ordinary mistakes.

Spent: 13h 21m active, 138.5M tokens, $8.46 (estimated; pi 2 sessions, claude-code 22 sessions without cost, codex 0 sessions; other tools not counted)
