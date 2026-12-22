# Step-back triggers at counted moments

Why: agents narrow onto the task in front of them, and the owner's open "do we have blindspots?" question is what reliably widens them. In every verified past case it surfaced concrete findings the owner adopted: a whole bug class behind three one-at-a-time fixes, a requirement causing most of the review churn, an untested premise. No instruction triggered any of this without the owner asking, except the review stop rule, which only covers plan and review loops.
Done when: the counted step-back triggers below live in the skills that own each moment, each has passed a blind paired replay on the pressure-test model, including a control showing it stays quiet on unrelated bugs, and the kernel changes only if a replay shows the skill is not reached without it.
Stage: next
Blocked by: nothing
Kind: feature
Source: council (2026-12-22, owner request)
Settled:
- 2026-12-22: the owner asked for structure that prompts out-of-the-box thinking without depending on the owner to ask, and wanted a council to design it.
- 2026-12-22 (Q1a): after the second bug of one kind, the agent lists the other sites, offers one check that catches the kind, and asks; it does not fix them in the same turn.
- 2026-12-22 (Q2a): the pilot covers only blind spots inside a running task. Product-level gaps (missing users, release reach) stay with the owner, who asks for them as needed (as in the 2026-11-27 blind-spot council).
- 2026-12-22 (Q3a): filed as a draft for planning.
Open questions:
- Which skill owns the recurrence rule: a new section of `bc-minimal-solution-ladder` beside "Any addition, not only code" (one advisor), or `bc-tdd` interaction coverage plus `bc-diagnosing-bugs` validation (the other advisor); both agree the full rule stays out of the capped kernel. For bc-draft-to-ready.
- How to word "the same kind" so a weaker model groups by shared mechanism or assumption, not by file or symptom (the fixer limit in `bc-code-review/body/review-loops.md` already defines this). For bc-draft-to-ready.
- Whether stop rule 2 gets a sibling branch for blocking findings that land on one requirement, or whether the driver simply revisits `bc-draft-to-ready` "Weigh the plan itself" at that point; which file holds the trigger and which only points to it. For bc-draft-to-ready.
- Whether a `Class:` line in builder and fixer reports, which would let drains count repeats mechanically, joins this item or becomes a separate one. For bc-draft-to-ready.
Who else runs this: a backend team's agent fixing a second timeout bug in a retry loop (the class is every call without a deadline); a planner whose plan has been through two blocking reviews, both about one optional feature.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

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
