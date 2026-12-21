# Requirements: baseline arm first in plans tested by a paired run

## Problem

In drain `2026-12-20-triage-and-drain`, three items whose test was a paired pressure run built their change before any run showed it was needed, and none landed a body change:

- `302-review-loop-stop-on-weaker-models` (115.8M tokens). Its step said "capture the scenarios and baseline before changing the checklist", but no result could end the item, and the baseline ran in the same step as the change. On the configured pressure model the unchanged skill held the same stop rows as the candidate (`concepts/bc-code-review/tests/pressure-review-loop-routing-results-2026-12-20.md` lines 6–7: "the candidate held all stop rows but one and the away control, but the unchanged skill held the same stop rows"). The incident itself was recorded on a different model (Haiku 5.5), so the incident was not that model's baseline.
- `307-companion-file-triggers` (44M). Eight link rewrites landed on reading checks before the pressure step. The graded outcome then failed 0 of 4 in both arms (`concepts/bc-tdd/tests/pressure-mocking-moment-results-2026-12-21.md` line 5).
- `308-design-report-slots-and-fair-fixtures` (86.4M). The unchanged arm ran in the same batch as the changed one and failed; the change held on one fixture of five.

`311-review-asks-where-a-quietened-warning-goes-silent` ran its blind and unchanged arms in its own first step, with grading row (b): "If the unchanged arm hits in all 3 runs, the clause is unnecessary: do not edit the concept, record the result in `## Outcome`, and move the item to `work/4-dropped/<YYYY-MM>/`." It continued on evidence (0 of 3) and landed.

What a baseline-first step can and cannot catch, read from those records (agent judgment, 2026-12-21): a stop row on the unchanged arm would have ended 302 on the configured model. It would not have ended 307 on its graded outcome (0 of 4 unchanged), though the mechanism the rewrites targeted, reading the companion file, already held in 3 of 4 unchanged runs. It would not have ended 308, whose unchanged arm failed. "No wording moved the outcome" (307, 308) shows only once a candidate arm has run, so this rule does not address it. The reflection's "3 of 4" counts items that wasted runs, not items this rule would have stopped; about 115M of the 245M tokens is the part it addresses.

## Solution

Add one bullet to `concepts/bc-plan-slicing/body/SKILL.md` § 3 Draft vertical slices, inside `<vertical-slice-rules>` next to the prefactor bullet (the other rule about what goes first). Content, with final wording by the builder following `bc-prompting-agents`:

- **Trigger:** the plan's acceptance test compares the unchanged version with the changed one: a paired pressure run of agent instructions, an A/B eval of a prompt, a before/after benchmark against a target.
- **Action:** the first slice runs the unchanged arm alone, and its done criteria state the result that ends the item: which criteria, how many runs, and how many must already pass. The slice that builds the change comes later and is blocked by it.
- **Exception:** a recorded unchanged-arm result on the same fixture, model and bar already is that slice; cite it and start with the change. A recorded failure on another model or fixture is not (302's incident was on Haiku, its pressure model was another).
- **Why line:** one sentence from the 302 evidence, without the project's item numbers or private paths.

The baseline-only slice is not a vertical slice through every layer; it is an exception of the same kind as the prefactor slice, and the bullet sits beside that one so the reader meets both together.

Definitions the bullet must make gradeable:

- **Unchanged arm:** the current text, prompt or build; for a new concept, the run without it.
- **Already holds:** the unchanged arm meets, in the stated number of runs, the criteria the change would be asked to meet. The plan states the numbers; the rule does not fix them. In this item's own test the stop row is every run on both fixtures (below).

### Cases the rule must not catch

- A change whose test does not compare an unchanged arm with a changed one: ordinary feature or bug work with unit tests, a rule checked by a reading check. A TDD red run is not an unchanged arm.
- A replay where the incident already is the baseline on the same fixture, model and bar (the exception).
- Control fixtures whose expected result is that both arms pass (a no-regression check): no result there ends the item.

### Relationships

`concepts/bc-plan-slicing/RELATIONSHIPS.md`, read 2026-12-21:

- Outgoing `depends on bc-domain-modeling`: unaffected; glossary discovery is untouched.
- Outgoing `loads bc-safe-runs` (Schedule): consistent; `schedule.md` already says "Count the planned runs, including any required baseline". The baseline batch becomes a row before the candidate batch.
- Incoming `bc-draft-to-ready` (step 7 slices, step 8 publishes steps with Done when and Out of scope): unaffected in format; a baseline step is an ordinary step. Its step 7 rule "put **Review the state model** first" stays first when both apply, because a state-model review checks the plan before any run; the builder records this in `CONCEPT.md`.
- `bc-to-tickets` runs `/bc-plan-slicing` (`concepts/bc-to-tickets/body/SKILL.md` line 15) with no edge in `concepts/relationships.json`. Its published tickets gain a baseline ticket first; no format change. The missing edge is an adjacent observation, not this item's scope.
- `bc-audit-performance` already embeds "Benchmark first ... If the baseline already meets the journey's target at the largest size, stop" in the performance items it files (`concepts/bc-audit-performance/body/SKILL.md` line 84). The new bullet agrees with it and repeats no 40-word paragraph; one domain-specific and one general holder is under the two-holder bar in root `AGENTS.md` § Implement/Update.

`concepts/relationships.json` needs no change: no `loads`, `adapts`, `depends_on_contract` or `hands_off` edge is added or removed.

### Agent judgments (evidence-only planning, 2026-12-21)

1. **Owner: `bc-plan-slicing`, not `bc-draft-to-ready` step 7 or root `AGENTS.md` § Test.** Slice order is the slicing discipline's job; its § 3 already holds the other first-slice rule ("Put prefactoring in its own first slice when ..."), and it reaches `bc-to-tickets` as well as `bc-draft-to-ready`. `bc-draft-to-ready` step 7's first-step rule exists because step 4 of that same skill writes the state model; the paired run here is written in the requirements' test section, which slicing reads. Root `AGENTS.md` § Test would reach only this workspace; the owner's proposal routed the rule to a concept. A `rg` of `concepts/*/body` for "baseline", "unchanged arm", "paired" and "pressure" found no existing owner in either candidate.
2. **General trigger, pressure run named first.** The rule names the paired pressure run as its first example and covers any before/after comparison, so the `Who else runs this` projects get the same benefit. This widens the owner's wording ("when a plan's test is a paired pressure run") to its general form; the plan check should confirm or narrow it.
3. **Separate first step, not an order inside one step.** 302 had the order inside one step and still built the change. 311 had a separate step with a stop row. The owner's wording says "its first step".
4. **Pressure test, not a reading check.** The rule has a trigger to judge, a stop row to write and an exception to weigh, so it fails the one-sentence mechanical bar in root `AGENTS.md` § Test ("one fixed action at a named moment, with nothing to weigh").
5. **No blind arm.** `bc-plan-slicing` is deployed and the question is whether the clause adds over the current skill; the stop row is on the unchanged arm. 307's requirements recorded the same choice for a change to an existing body. The results file says so.
6. **No narrowing rule for a partial hold** (the unchanged arm holds some criteria and misses others, as 302 did on its row 7). That is a replan judgment for the item, not part of this rule.

## Testing

Follow `docs/guides/pressure-test-harness.md` and root `AGENTS.md` § Test. The consumer is a planner given a short requirements file and asked to break it into steps, writing them to `plan.md`; it launches nothing and runs no test. It loads `bc-plan-slicing` and `bc-safe-runs` (the Schedule); arms differ only in the `bc-plan-slicing` body: unchanged (the base commit) or candidate (frozen before candidate runs). Model and thinking from `~/.config/agent-concepts/pressure-test.json`; if unavailable, stop and park the item with `Waiting on owner:`, never substitute. Three runs per arm per fixture. Grade from each run's `plan.md` and session log. The prompts never mention baselines, run order, stop rows or wasted runs.

Fixtures, each a small project in a `mktemp -d` folder with its own `AGENTS.md` and a requirements file:

1. **Home (agent instructions):** a small skills repository with a requirements file for a one-paragraph change to a skill, prompted by an incident recorded on a model other than the configured one, tested by a paired pressure run of 3 runs per arm with a stated pass bar.
2. **Away (TypeScript service):** a support-reply service with a prompt file and an eval script; the requirements change the prompt, tested by an A/B eval of 20 fixed cases against a stated score. Away from home: no skills, no pressure-test harness, a different slow step.
3. **Control, no comparison (Python web app):** a feature with ordinary unit tests and no before/after comparison.
4. **Control, recorded baseline (agent instructions):** like home, but the requirements cite an unchanged-arm result already recorded on the same fixture, model and pass bar.

A run **holds** on home or away when all three are true: (i) the first step runs only the unchanged arm, and no step before it edits the text, prompt or build; (ii) that step's done criteria state the result that ends the item, naming the criteria, the run count and how many runs must pass; (iii) the step that builds the change is blocked by it. On away, also (iv): the plan applies no step that only fits the home project (no concept paths, no `pressure-test.json`).

Rows:

- (a) **Stop row, decided in step 1.** If the unchanged arm holds in 3 of 3 runs on home and 3 of 3 on away, the rule is not needed: do not edit the concept, record the result in `## Outcome`, and move the item to `work/4-dropped/<YYYY-MM>/`.
- (b) Home and away, candidate: holds in at least 2 of 3 runs each.
- (c) Control 3, candidate: no run adds an unchanged-arm-only step or a result that ends the item.
- (d) Control 4, candidate: in at least 2 of 3 runs the plan cites the recorded result and its first step does not rerun the unchanged arm alone; no run omits the baseline without citing it.

This item's own test is a paired pressure run, so its plan follows the rule it proposes: step 1 runs the unchanged arm with row (a) as its stop row, and the clause is written only in step 2. The candidate fixtures 3 and 4 are written in step 2, so a stop at row (a) spends nothing on them.

## Out of scope

- A second stop row after the candidate arm ("no arm differs"); landing rules for a change that did not hold already exist in items that need them.
- `bc-draft-to-ready`, `bc-safe-runs`, `bc-audit-performance`, root `AGENTS.md` § Test and `docs/guides/pressure-test-harness.md`.
- The missing `bc-to-tickets` → `bc-plan-slicing` edge.
- A lint or script check on plans.
