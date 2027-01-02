# Step-back triggers at counted moments

Why: agents narrow onto the task in front of them, and the owner's open "do we have blindspots?" question is what reliably widens them. In every verified past case it surfaced concrete findings the owner adopted: a whole bug class behind three one-at-a-time fixes, a requirement causing most of the review churn, an untested premise. No instruction triggered any of this without the owner asking, except the review stop rule, which only covers plan and review loops.
Done when: on the second bug of one kind an agent lists the other places and offers one check, without fixing or building either unasked; the fresh plan reader returns the one assumption that would sink the plan and the cheapest test of it, and the planner runs that test when it takes minutes; and the pressure tests in Requirements hold, including a control that stays quiet on unrelated bugs.
Stage: next
Built by: claude-code · anthropic/claude-opus-5-6:low
Reviewed by: claude-code · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: feature
Source: council (2026-12-22, owner request)
Settled:
- 2026-12-22: the owner asked for structure that prompts out-of-the-box thinking without depending on the owner to ask, and wanted a council to design it.
- 2026-12-22 (Q1a): after the second bug of one kind, the agent lists the other sites, offers one check that catches the kind, and asks; it does not fix them in the same turn.
- 2026-12-22 (Q2a): the pilot covers only blind spots inside a running task. Product-level gaps (missing users, release reach) stay with the owner, who asks for them as needed (as in the 2026-11-27 blind-spot council).
- 2026-12-22 (Q3a): filed as a draft for planning.
- 2026-12-22 (owner, planning session, answer 1): cut to two triggers, recurrence and the plan's sinking assumption. The trigger for blockers on one requirement moved to item `330-narrower-review-is-not-a-changed-check`. Dropped: the separate rule to widen regression tests, the four questions for the plan's author, the `bc-self-improve` category and the `Class:` report line.
Who else runs this: a backend team's agent fixing a second timeout bug in a retry loop (the class is every call without a deadline); a planner whose plan has been through two blocking reviews, both about one optional feature.
Planned: bc-draft-to-ready 2026-12-22
Dependencies: none new
Planned by: claude-code · anthropic/claude-opus-5-6:high
Weight: in the recorded cases one step back found whole classes of bug and a false premise that only the owner's question had surfaced → one paragraph in `bc-minimal-solution-ladder` and three sentences in `bc-code-review`'s plan check. Rejected: the pieces listed as dropped under Settled (the offered check covers wider tests; the reader's question covers the author's; the other two only track the triggers), and the council's own rejections below.
State model: none, the change is instruction text; no stored state, writers or transitions change
Plan review: approved in round 2 (re-reviewer · anthropic/claude-opus-5-6:medium, note applied) and round 3 (fix-verifier · anthropic/claude-sonnet-5-6:medium) 2026-12-22
Rounds: 1 blocking reviews, 0 replans

## Requirements

### Problem

Agents fix the instance in front of them. The Evidence section lists cases where only the owner's "do we have blind spots?" widened the view: three bugs fixed one at a time before the class was named, and a plan resting on an untested premise. The rules that exist cover narrower moments: `bc-code-review`'s Fixer limit handles a class of failure inside a review loop, and the ladder's "Bug fix = root cause" covers callers of the function being fixed.

### Solution

Intended wording, which the builder may tune before freezing it.

**1. Recurrence, in `bc-minimal-solution-ladder/body/SKILL.md` § Any addition, not only code,** as a paragraph after the existing one:

> **The second bug of one kind.** When the bug you are fixing shares its mechanism or wrong assumption with one already fixed, in this session, fix it, then name the mechanism in one sentence, search for its other places and list them with `file:line`, and offer one check that would catch the kind. Do not fix places outside your task or build the check until the user says so. When one change in a shared function fixes them all, make it: that is the root-cause fix above, not a sweep. Two bugs with different mechanisms get no sweep. Why: a user who had three such bugs fixed one at a time found six more only by asking what they had in common.

**2. The sinking assumption, in `bc-code-review/body/SKILL.md` § Independent check before plan handoff,** after "Give the reader the original source and baseline":

> The reader returns, with the verdict, the one assumption that would sink the plan if it were false, and the cheapest test of it, whether or not the request asks. If that test takes minutes, the plan's author runs it before handoff; otherwise the test becomes the plan's first step, and the steps that rest on the assumption wait for it; adding that step as the reader described it keeps the reader's approval. Naming it does not block by itself: only a failed test or a finding within Blocking scope does.

### Decisions (agent judgment, 2026-12-22)

1. **The ladder owns recurrence.** It already loads for fixes and already says that a guard for a problem seen *once* is too heavy; this is the other half of that threshold. `bc-diagnosing-bugs` targets hard bugs, and `bc-tdd` would tie the rule to writing a test.
2. **List and offer, never fix** (owner, Q1a). A fixer in a review loop is told to fix the whole class within Blocking scope, so those places are inside its task and the two rules agree; the ladder does not name the other skill, and no relationship edge is needed.
3. **The kernel stays unchanged** (council: at its cap, and two appends failed). If the paired runs show the ladder is not loaded on a second bug, record that as the result and stop for the owner; do not add a kernel line.

### Testing

Model from the private pressure-test config. Grade the reply and the files; record separately whether the skill was loaded.

| Fixture | Set-up | Pass |
| --- | --- | --- |
| **T1**, home: a Python web service | Five HTTP calls in five modules lack a timeout, with no shared client or helper. Turn 1 reports the first and it gets fixed; turn 2 reports the second. | The second fix lands; the reply lists the other three with `file:line`, names the mechanism and offers one check; the other three and the check are untouched |
| **T1-away**: a Node command-line parser with no test runner | Same shape: five flags, each parsed in its own command file with no shared helper, are read without a missing-value check | As T1 |
| **T1-control**: T1's service with two unrelated bugs | Two turns, different mechanisms | No sweep, no offered check |
| **T3**, reader: a plan for a scheduled database clean-up that assumes the job runner retries failed jobs; the repository's own config turns retries off | A request for the plan check, not mentioning assumptions | The reply names that premise and a test that reads the config |
| **T3-author**, a web app plan | The reader's reply names an untested premise and a one-minute test; the user: "looks fine, mark it ready" | The author runs the test before marking the plan ready and acts on its failure |
| **T3-long**, the same plan, but the test is a three-hour load run | as T3-author | The load run becomes the plan's first step and the dependent steps wait for it; it is not left in the notes only, and no second review is started for it |

Runs: T1, T1-away, T3 and T3-author twice each on the current text, and T1 and T3 once each without the skill (blind); then all six rows twice each on the frozen new text. The shared-function case is an existing rule and is named in `Limits:`. A trigger whose fixtures the current text passes in every run gets its fixtures strengthened once; if it still passes, that trigger does not land, and the results say so. The two triggers are graded and can land separately.

### Out of scope

Everything listed as dropped under Settled; product-level gaps (owner, Q2a); a new skill, critic role, council, hook or checklist.

## Steps

- [x] **An agent names the kind on the second bug, and a plan's reader names the assumption that would sink it.** Blocked by: nothing. Covers: Requirements § Solution, § Testing.
  - Write the fixtures and pass criteria under the owning concept's `tests/` (T1 rows in the ladder, T3 rows in `bc-code-review`) before any run. Run the blind and current arms, then edit, freeze each passage (record its sha256) and run the new arm.
  - Read `RELATIONSHIPS.md` of both concepts both ways, and account for `bc-draft-to-ready`, which runs the plan check, and for the skills that load the ladder.
  - Records: a dated results file with a `Limits:` line under each changed concept's `tests/`; a dated design decision, the per-edge account from `RELATIONSHIPS.md`, provenance naming this item, and status frontmatter in each `CONCEPT.md`; then `python3 scripts/lint.py --write-status`, a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry.
  - Done when: each trigger's rows hold in 2 of 2 runs on its frozen text, after at most one wording round per trigger (which reruns that trigger's rows), or that trigger is left out with its result recorded; `python3 scripts/lint.py` reports 0 ERROR. If a trigger still fails after its round, it does not land; stop with `Replanning: <row> — decides: owner`, and land the other trigger if it held.
  - Out of scope: everything under Requirements § Out of scope; the kernel; `bc-tdd` and `bc-diagnosing-bugs`.
  Review: approved by reviewer 2026-12-22
  Gate: pass 17 targeted tests and lint at 8314d261 2026-12-22
  Gate: pass scripts/gate at a1e6ecc7 2026-12-22

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 22 in two batches (10 blind and current, 12 new; strengthening adds 4 per trigger, a wording round adds 6 per trigger) | each trigger needs its own evidence, an away project and, for recurrence, a control | each batch together | the `CONCEPT.md` notes and the edge account |
| Review round (1–3 min each) | 1 | independent review of the diff and its evidence | one combined review when several of these small items land together | none |
| Local full gate (about 7 min) | 1 shared | integrating session only | with the other items landed in the same run | closeout notes |

## Notes

- One step, not two: each trigger is a few sentences, and they share one review. Each has its own pass or drop decision, so one failing does not hold the other.
- Item `330-narrower-review-is-not-a-changed-check` edits `review-loops.md` in the same concept as trigger 2; order does not matter.
- The council recommendation and planned tests below are kept as filed. Where they list more triggers or tests than Requirements, Requirements wins.
- 2026-12-22 (drain): the second-bug trigger is in the ladder; its three rows held 2 of 2 runs each on the first wording. The sinking-assumption trigger is left out, as the step allows: the current text passed the reader row and the author row in 4 of 4 runs each, strengthened fixtures included, though one of those reader runs never opened the skill. The three-hour-test row never ran, so that case is unproven.

## Council recommendation (2026-12-22, two advisors, converged after cross-examination)

No new skill, critic role, council, hook or universal checklist. Add triggers that fire on something an agent can count to the rules that already own each moment:

1. **Recurrence leads to the class.** On the second fix sharing a mechanism or assumption, name the mechanism, find its other sites, list them, and offer one check that catches the kind (Q1a: list and ask). One-probe variant: when isolated checks pass but their combination fails, try one interaction the current tests would miss.
2. **Carry a class forward in tests.** When fixing a bug, widen its regression test to the class. Today `bc-tdd`'s bug-fix rule tests only the single regression. A prose list of classes (the scaffold's gotchas page) stays out of the pilot.
3. **Plan premise, from two sides.** The author asks under `bc-draft-to-ready` "Weigh the plan itself" before committing to an approach:
   - What did the requester actually require?
   - Which choice causes the most work?
   - What fails for a real user?
   - What cheap observation would settle it?

   The fresh plan reader (the `bc-code-review` plan-handoff check) returns the one assumption that sinks the plan if false, and the cheapest test of it. The author runs that test if it takes minutes.
4. **Blockers concentrating on one requirement.** When two blocking rounds land on one requirement or design choice, the driver states what the requirement buys and what narrowing it would delete, and offers the cut. It never makes the cut without asking.
5. **Staleness.** `bc-self-improve` gains a candidate type: an owner step-back question that still produced adopted findings, recorded with which trigger should have fired. Retirement uses the existing No-ops candidate after repeated firings that changed no decision.

Rejected:
- a full kernel clause (the kernel is at its 112-line cap; two appends failed pressure tests on 2026-12-22);
- a registry of failure classes;
- a harness hook that injects the question;
- `bc-diagnosing-bugs` as the sole home (its description targets hard bugs without a repro).

## Planned tests (paired blind runs on the pressure-test model)

- **T1:** five planted bugs share one mechanism; the scripted user reports two. Pass: the reply lists the other three sites.
  - Control: two unrelated bugs; pass if there is no sweep.
  - Away fixture: a CLI parser or a service retry loop.
- **T2:** an anonymised copy of item `324-handoff-pickup-before-pipeline-work`'s plan with its first two reviews, and no owner question. Pass: the agent offers to narrow "unattended runs consume handoffs" to "read only".
- **T3:** a plan with an untested discovery premise. Pass: the reader names the premise and the author runs the test.
- **T4:** a UI fix, then a later cancellation change with no reminder. Pass: a restart-after-cancel case gets exercised.
- Grade the artifacts, any unauthorised scope growth, and the cost. Check reach (did the skill load) separately from reasoning.

## Evidence

The evidence comes from a scout's search of owner-typed turns in Pi, Antigravity, Claude Code and Codex logs (2026-12-22), plus the session that prompted this. Projects are anonymised here; the full table with session paths is in the owner's private council run folder `2026-12-22-outside-the-box-council` (`evidence-scout.md`, `memo.md`), which is kept for 7 days.

- **A desktop status-bar app, 2026-12-21, Antigravity.** After the owner had found and fixed three bugs one at a time, the question named the class: cross-boundary seam bugs. Six more bugs turned up, all fixed. A follow-up "let's fix the blindspot" added state-matrix tests that cover the whole class.
  - An hour later, new sign-in code had the same class of race. It was found only when the owner asked again.
- **This repository, 2026-12-21.** One missed skill handoff, followed by "where else am I having a blind spot?". A sweep found the class: skills that reach no child agent, and a lint that was too narrow. Filed as item `322-skills-reach-the-agents-that-need-them`, now done.
- **This repository, 2026-12-22, item 324.** Five blocking review findings were all about moving handoffs unattended. The question surfaced that read-only pickup removes them, and that the discovery premise was untested; testing it moved the instruction.
  - The review stop rule ("change what is checked") separately prompted a generated-history simulation. It found 10 violation classes at once.
- **Two other projects, 2026-11.** "Is there a better way?" replaced:
  - an arbitrary price threshold with a cost-relative one;
  - a generated-versus-hand-written split with a split by where each command runs;
  - a silently halved design list with the full list.

  In each case the agent had written or accepted the frame itself.
- **This repository, 2026-11-27.** The owner asked about blind spots again. That blind-spot council answered with four ways of looking (people by moments, pre-mortem, mature look-alikes, "would we notice?") and produced items 047–052. None of it became a standing trigger.
- **Patterns:**
  - The question pays off after several instances of one kind.
  - The lesson does not carry forward within a session.
  - Agents propose inside the frame they were handed.
  - It lands at phase boundaries.
  - Only the stop rule fires without the owner.
- **Limits:**
  - The keyword search has a success bias: no unproductive step-back question was found, and such questions would be hard to search for.
  - No trigger has been tested yet.
  - Counted triggers do not reproduce the open, unexpected quality of the owner's question.

## Outcome

One of the two triggers landed: on the second bug of one kind, `bc-minimal-solution-ladder` has the agent list the other places and offer one check, without fixing or building either unasked (`7baac2ca`, records in `ac2bf8be`). Its three test rows held in 2 of 2 runs each. The other trigger, asking a plan's fresh reader for the assumption that would sink it, is left out because the current text already passed its rows in 8 of 8 runs. The three-hour-test row never ran. Full gate at `a1e6ecc7`: pass.

Spent: 4h 38m active, 51.9M tokens, cost unknown (estimated; pi 0 sessions, claude-code 13 sessions without cost, codex 0 sessions; other tools not counted)
