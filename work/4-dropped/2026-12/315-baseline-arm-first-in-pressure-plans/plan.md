# Baseline arm first in pressure-tested plans

Why: In drain 2026-12-20-triage-and-drain three of four items whose test was a paired pressure run built their change before learning that the unchanged text already held, or that no wording moved the outcome (items 302, 307 and 308: about 245M tokens for no landed behaviour). Item 311 ran its unchanged baseline first with a row that could end the item, and it landed.
Done when: `concepts/bc-plan-slicing/body/SKILL.md` tells a planner whose acceptance test compares an unchanged arm with a changed one to put the unchanged arm alone in the first step, with a stated result that ends the item, before the change is built; and a pressure test shows planners with the clause write plans that way on a home and an away fixture without catching the two controls; or the unchanged skill already does and the item is dropped with that evidence.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder), proposal 1; owner picked it 2026-12-21
Who else runs this: a TypeScript service team changing a support-reply prompt checked by an A/B eval: the first step scores the current prompt on the eval set, and the item ends if it already meets the target; a Rust CLI maintainer with an export-speed target checked by a before/after benchmark: the first step benchmarks the current build and stops if it already meets the target. A Python web app feature with ordinary unit tests has no unchanged arm, and the rule does not fire.
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Weight: about 115M tokens per item that builds a change its unchanged arm already passes (302; the rule would not have stopped 307 or 308) → one bullet in `bc-plan-slicing` § 3 beside the prefactor rule, tested by 18 dry planning runs. Considered and not built: a clause in `bc-draft-to-ready` step 7 (slice order is slicing's job, and `bc-to-tickets` would miss it), a sentence in root `AGENTS.md` § Test (reaches only this workspace; the owner routed it to a concept), a lint check (whether a test compares arms is a judgment), a second stop row after the candidate arm (the evidence does not show it would have ended an item before the cost was spent).
State model: none, the diff adds a slicing rule and planning fixtures; no item fields, writers, transitions or stored state change
Plan review: pending

Requirements, the evidence read from items 302, 307, 308 and 311, and the agent judgments behind this plan: [requirements.md](requirements.md).

## Steps

- [ ] **Home and away fixtures and the unchanged arm.** Blocked by: nothing. Requirements § Testing, fixtures 1 and 2, row (a).
  - Write fixtures 1 (home) and 2 (away) as sanitized scenarios with expected outcomes under `concepts/bc-plan-slicing/tests/`, and the grading rule for a run that holds. Run the unchanged arm, 3 runs per fixture, and file dated results there with a `Limits:` line. Keep raw logs and session files in a machine-local run folder, never in the repository. Name the results file in `concepts/bc-plan-slicing/CONCEPT.md` § Tests and add a `.bc-agent/log.md` entry.
  - Done when: both fixtures and the 6 unchanged runs are filed and graded, and row (a) is decided and recorded in the item's Notes. If row (a) ends the item, `## Outcome` says so with the counts, the item is in `work/4-dropped/<YYYY-MM>/`, and `python3 scripts/lint.py` passes.
  - Out of scope: editing or drafting the clause in `concepts/bc-plan-slicing/body/`; fixtures 3 and 4; a blind arm (requirements, agent judgment 5).
- [ ] **The clause, the controls and the candidate arm.** Blocked by: Home and away fixtures and the unchanged arm.
  - Read `concepts/bc-plan-slicing/RELATIONSHIPS.md` both ways and confirm requirements § Relationships against the clause as written. Add the bullet to `concepts/bc-plan-slicing/body/SKILL.md` § 3 inside `<vertical-slice-rules>`, next to the prefactor bullet, per requirements § Solution, and freeze it (record its sha256). Write fixtures 3 and 4. Run the candidate arm, 3 runs on each of the four fixtures, and file dated results beside step 1's. Update `concepts/bc-plan-slicing/CONCEPT.md` (a dated design decision with the edge accounting and the state-model ordering, provenance naming the reflection report by its title only, test status), regenerate `docs/status.md` with `python3 scripts/lint.py --write-status`, update `index.md`, add a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry, then run `python3 scripts/lint.py` and `python3 scripts/lint.py --write-relationships` (no diff expected).
  - Done when: rows (b), (c) and (d) hold on the frozen text, the results state their limits, and lint passes. If a row fails, the clause does not land: keep it as a patch in the run folder, name it in the results file, and leave the step unticked for the driver.
  - Out of scope: everything under requirements § Out of scope; wording rounds after grading; teaching the fixture prompts the answer; editing other skills to compensate.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 18 in two batches | 3 runs × 2 fixtures for the unchanged arm; 3 runs × 4 fixtures for the candidate. The unchanged arm runs alone first because row (a) can end the item | 6 unchanged runs together in step 1, then 12 candidate runs together on frozen text in step 2 | Step 1: write the results skeleton and grading table. Step 2: read `RELATIONSHIPS.md` and draft the `CONCEPT.md` entry |
| Worker build with pressure tests (6–19 min each) | 2 | One builder per step; step 1 may end the item | One worktree per step | Driver reviews and lands step 1 |
| Review round (1–3 min each) | 1 per step | Independent review of each step's diff and evidence | One packet per step | none |
| Local full gate (about 7 min) | 1 shared | Integrator only | Integrated batch | Prepare close-out notes |

## Notes

- This item's own test is a paired pressure run, so its plan follows the rule it proposes: step 1 is the unchanged arm with stop row (a), and no wording is drafted until it is decided.
- No self-gating: `bc-plan-slicing` is read by planners, not by the drain that builds or reviews this item. Shared files at integration: `index.md`, `.bc-agent/log.md`, `CHANGELOG.md` and the generated `docs/status.md`.
- Item 316 (`316-check-a-child-at-its-missed-estimate`) is planned in parallel and targets `bc-durable-subagents`; no shared body file.

## Evidence for a later keep, merge or drop decision (2026-12-21)

This item was planned in the session that filed it and then checked independently. The check asked for changes, and they are **not applied**: the owner decided on 2026-12-21 that reflection findings land as drafts and are planned in a later session. Treat the requirements and steps as an unreviewed proposal.

**The premise did not survive checking.** The `Why:` line repeats the reflection's claim that the rule addresses three items. Against the records it would not clearly have stopped any of them:
- Item 302's own bar was Haiku 5.5 low, and on that model the unchanged skill failed, so a stop row on the unchanged arm would not have fired. Its tokens went into three candidate wordings that changed nothing. Only its secondary pairing on the configured model already held.
- Item 307: unchanged 0 of 4. Item 308: the unchanged arm failed on its fixtures.
- The waste in all three was "no wording moved the outcome", which is visible only after the changed arm runs. This rule does not address it.
- What remains is one item (311) where baseline-first worked.

Other blocking findings of the plan check:
1. The stop row asks the unchanged arm for 3 of 3 while the change needs only 2 of 3, so a change with no effect could still land. Use the same bar and require the candidate to hold in more runs than the unchanged arm.
2. The "control fixtures where both arms pass" branch has no test.
3. "First slice" collides with the prefactor-first rule in the same block and with the state-model-first rule in `bc-draft-to-ready` step 7; word it as "before any slice that changes the text, prompt or build".
4. The rule is already held for execution by `concepts/bc-optimize-code/body/SKILL.md` ("If the baseline already meets the stop value, report it and stop") and `bc-audit-performance`, and `bc-writing-plans` names what to capture before a before/after comparison. The plan counted one holder. With two holders the project's rule is to split a module or show the planning-time rule is a different rule.

Scope note: the planner widened the trigger from "paired pressure run" (the owner's wording) to any before/after comparison. The check found that defensible for a public skill.

Cost if built as planned: 18 dry planning runs plus a review round, for one bullet.


## Outcome

Dropped by the owner on 2026-12-21, before any build. The independent plan check showed the premise did not hold: a baseline-first step would not clearly have stopped any of the three items the reflection cited (302's own bar was a model on which the unchanged skill failed; 307 and 308 had failing unchanged arms), and stopping when a baseline already meets its target is already held by `bc-optimize-code` and `bc-audit-performance`. The evidence section above has the detail. What remains unaddressed is the real waste in those items: wording changes that did not move the outcome.
