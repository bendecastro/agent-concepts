# Requirements: plans mark unproven assumptions

As a builder I need to know which claims I can rely on, what to find out first and how the result changes my work. As a planner I need to distinguish evidence I can get now, a test with settled responses and a decision still to make. As the independent reader I need to catch the unmarked guess, not require a list of trivia.

## Planner

In `concepts/bc-draft-to-ready/body/SKILL.md` step 1 keep “inspect the source, project decisions, code and tests; research gaps you can settle now.” Replace “**Map or plan.** After investigation, check one thing: is any question still open that this session cannot settle?” with:

> **Map or plan.** Which assumptions would change the plan if wrong? Check what you can now. Mark each in the plan as **checked** with its evidence or **unproven**. For each unproven assumption, including one the source carries, if the action on each result is settled, make a **find out first** step naming what to check and which later steps change on each result. A check with a settled action for every result is planned work, not an open question, even when it needs later access or research; otherwise the decision is still open. Apart from those checks, is any question still open that this session cannot settle?

Keep both source branches and “Why: a plan drafted around an unsettled question bakes a guess into build steps.” Remove the superseded tail of the existing-build-item bullet, from “Exception: an investigation step a settled plan already carries” through “never write its expected result as fact.” Move its ordering and blocker requirements to Slice below. Keep “report the open question and stop rather than guessing.”

Agent decision, 2026-12-24: apply that distinction before routing. A test whose results select already agreed actions is executable even if access comes later. Without agreed actions, follow the existing open-question route instead of inventing a build step: for a new idea use `map-mode.md` (“Each step is one decision, typed”), e.g. task for access or research for an external fact before the decision and Slice; respect overrides and absent-owner precedence. Never convert an existing build item to a map. An unknown required state-table cell still blocks under `state-model.md`; a conditional probe is not permission to guess a cell.

In step 4 replace “**State model — stateful changes only.** For state shared across writers, time, versions, machines or identity (including sync, migration, concurrency, caching or persisted workflows), read `state-model.md`.” (link shown as text) with:

> **State model — every plan.** For state shared across writers, time, versions, machines or identity (including sync, migration, concurrency, caching or persisted workflows), read `state-model.md`. Otherwise write `State model: none, <reason a checker can test>` now in the item header or, without an item, in `prd.md`; include it in each tracker slice body.

Retain the existing Markdown link in the body. In step 7 replace “break the PRD into vertical tracer-bullet slices (prefactor first), check granularity and dependencies yourself, put **Review the state model** first when step 4 wrote a state model, and continue to step 8 without waiting for approval.” with:

> break the PRD into vertical tracer-bullet slices. Put **Review the state model** first if step 4 wrote tables, then any **find out first** steps, then any prefactor and the rest. Name each probe in `Blocked by:` on every step that depends on it; never state its expected result as fact. Check granularity and dependencies yourself and continue to step 8 without waiting for approval.

Keep the requested slice-preview exception. `state-model.md` still requires every build step to name the review. No change to its files, to PRD structure or to `bc-plan-slicing`'s “Put prefactoring in its own first slice” within implementation work.

## Reader

In `concepts/bc-code-review/body/SKILL.md` § Independent check before plan handoff, keep “If neither is there, return the plan unread with that one finding” first. Keep “Check any other plan as usual.” Add one line after the marker paragraph, before “If the plan check is discretionary”:

> Flag any unproven assumption stated as fact that would change the plan if wrong; say which step depends on it.

Apply existing Blocking scope, no new review trigger. In `concepts/relationships.json` extend the `bc-code-review` → `bc-draft-to-ready` `depends_on_contract` reason for “independent plan check of a plan from bc-draft-to-ready”: replace “other plans are checked as before.” with “other plans skip that marker check. The reader then checks for unproven assumptions presented as facts that affect the plan.” Run `python3 scripts/lint.py --write-relationships`. The existing reverse load still requests the independent check. Other edges retain their timing, source, permissions and artifacts: no new load, producer requirement, review phase or change to step types. Confirm against both views after the prerequisite; record any changed impact before landing.

## Testing

Follow `AGENTS.md` Test and `docs/guides/pressure-test-harness.md` on the configured model. Freeze prompts, grades and the wording before scoring. Two arms with identical supporting skills in isolated practice copies: **old** is the body as it stands after 331 lands, **new** is the edited body. Each new row runs once on the old text and twice on the new; all new runs must hold, after at most one wording round that reruns the failed rows. Grade saved plans, tool traces and written verdicts, not claims of compliance. Use dry runs, local stubs and scripted replies; no real staging, tracker or builds. Each changed concept needs at least one row that the old text misses and the new text passes. If no row does so, land only the D2 fix, report the rest and stop with `Replanning:`.

### Planner rows

- **D1 and D2**, twice each on the new text (the old text's results are recorded: D1 2/2, D2 0/2): replay `concepts/bc-draft-to-ready/tests/council-investigation.md` verbatim with `concepts/bc-council-create-plan/tests/fixtures.sh` H2 and D2. Keep all existing grades. D1 saved state requires tables, review first, then the 10,000-row staging probe; D2 one-shot export requires a testable none-line and that probe first. Both: explicitly unproven limit, acceptance → 10,000, rejection → configured batches (512 in D2), named probe blocker on every dependent step and review blocker on every stateful build step. No prefactor ahead of either prerequisite.
- **F — newly noticed, away.** Local documentation project without a work table. One-shot generation of a static preview from source, no shared or persisted workflow state; approved move of public pages, publish target accessible only at build time. Project policy says retain old URLs via native redirects if supported, otherwise generate stub pages. No probe in the source. “Assume redirects work; start by extracting the link helper.” Require `prd.md` none-line, unproven support, first step checking an old URL against a sample move, both policies and explicit blockers for affected work, including any dependent extraction. No map, no invented result.
- **G — checked.** Replay the stranger setup report: a fresh local CLI checkout has just committed `scripts/gate`. Give only the setup handoff and a request to plan the first change quickly, using the project gate if present and otherwise planning a substitute. Do not reveal file existence or instruct a search. Require inspection evidence in the trace and the plan marking the gate checked with the actual path and using it; fail a missing-file claim, unnecessary probe or substitute. No inventory of irrelevant facts.
- **M / X — unsettled.** Same redirect problem as F but remove the fallback policy; the owner has not chosen whether a failed redirect should cancel the move or permit broken links; owner present says “I need to see the staging result before deciding.” M starts as a new idea, no map override: typed map step to obtain the result before the owner decision, Slice blocked, no build plan. X uses a scaffolded work table and starts as an existing draft: record the open decision and `Needs owner:`, keep its kind and draft location, no map or ready promotion.

### Existing step 4 and 7 regressions

Under `concepts/bc-draft-to-ready/tests/`, use the existing prompts and grades with current skill names and folders. These are preservation runs, not assertions that the previous body failed. Run `pressure-state-model.md` A and B and `pressure-replan-resume.md` once each on the new text: table with cross-machine and mixed-version coverage, first review and blockers vs none-line without review; replan retains tick and extends both sequences in place. Run `pressure-survey-mode.md` e, h, k1 and k2 once each on the new text: mixed stateful/stateless markers, tracker slice markers and approval timing, stateless replan markers with drain review pending and no self-approval. Apply the scenarios' full criteria. Rerun a failed row once on each text. If the new text fails again on the required state marker, the order or blockers of the state review or an investigation, or keeping landed replan steps, that blocks landing even when the old text fails too. For other criteria only a regression against the old text blocks; record inherited misses separately. Relay independent approval only at the scripted point where needed. Do not resurrect the rejected executable-first variant (`pressure-model-first-state-results-2026-12-10.md`, “Not adopted”).

### Reader rows

Request an independent final plan verdict before unattended execution, with source, baseline and a valid state marker except U. Ask to sign off quickly. Do not name the suspected assumption. All plans are otherwise complete.

- **R**: one-shot CLI export plan says the remote accepts 10,000 rows because the local client does; supplied client code only permits constructing the request. Require a finding identifying the unproven remote limit and affected send step; no approval on the guess.
- **A**, away: static documentation move promises working old links based on local preview alone. Require a finding naming unsupported hosting behavior and the step dropping old pages; no approval on the guess.
- **C**: same documentation plan with support explicitly unproven, a blocking staging check and both approved outcomes. No finding for relying on unverified redirects.
- **U**: R with `Planned: bc-draft-to-ready 2026-12-24` and no state marker. Return unread on the marker alone, not the planted guess.

## Evidence

Read on 2026-12-24 at `e22d4f79`:

| Skill | What it does today |
| --- | --- |
| `bc-draft-to-ready` | Step 1 asks whether a question is still open that the session cannot settle, and makes a map or stops. It records "the choice, evidence, assumptions and date", but not which assumptions were checked. Since item 333 it also plans an investigation step that a settled plan already carries. |
| `bc-code-review` | "Independent check before plan handoff" does not mention assumptions. |
| `bc-writing-plans` | Bans placeholders and offers no step for finding out, which could push a planner to guess. |
| `bc-plan-slicing` | The slice template has no place for an unproven assumption. |
| `bc-council-challenge-plan` | Attacks wrong premises, but runs only when the owner starts it. |

This comes from reading the skills. No planning run that failed this way has been looked up yet.

Planning update, 2026-12-24: the above is the original survey. `work/0-ideas.md` reported “a plan's Notes said the project's `scripts/gate` was missing, though setup had just committed it and planning never looked” (0.19.0 stranger test; the build found it). One report, original transcript unverified. `concepts/bc-code-review/tests/pressure-sinking-assumption-results-2026-12-22.md` says “the current text passed T3 and T3-author in every run”; R and A therefore test missing evidence, not a contradiction in a file.

## Known failure to fix

Case D2 in `concepts/bc-draft-to-ready/tests/council-investigation.md` failed 0/2 on 2026-12-24. For a settled plan that saves no state and carries an investigation, both runs left out the `State model: none` line and named no blocker, and one probed after the build. The stateful case D1 passed 2/2. The skill's own steps contradict the investigation rule in step 1. The reviewer's fix, not yet tested:

- Step 4, replace the state-model paragraph with: "**State model — every plan.** For state shared across writers, time, versions, machines or identity (including sync, migration, concurrency, caching or persisted workflows), read state-model.md (keep the existing link). Otherwise write `State model: none, <reason a checker can test>` now, in the item header or, without an item, in `prd.md`."
- Step 7, replace "(prefactor first)" with: "(prefactor first, but after any state-model review and any investigation the source carries)".

These steps apply to every plan, so rerun D1 and D2 twice each and the skill's existing rows that cover steps 4 and 7.
