# Requirements: plans mark unproven assumptions

As a builder I need to know which claims I can rely on, what to find out first and how the result changes my work. As a planner I need to distinguish evidence I can get now, a test with settled responses and a decision still to make. As the independent reader I need to catch the unmarked guess, not require a list of trivia.

## Planner

Four replacements in `concepts/bc-draft-to-ready/body/SKILL.md`, each rule in one place and no new section. Start from the current text, not from the unlanded candidate. The replan of 2026-12-24 set this wording; it adds 373 bytes to the current file, where the failed candidate added 1,203.

**1. Which assumptions count (step 1).** Keep “inspect the source, project decisions, code and tests; research gaps you can settle now.” Replace “**Map or plan.** After investigation, check one thing: is any question still open that this session cannot settle?” with:

> **Map or plan.** Which assumptions, the source's included, would change a step if wrong? Check what you can now and write each in the plan as `Checked: <claim, evidence>` or `Unproven: <claim>`. An instruction to assume it, a fallback or a local stub is not evidence. If what to do on each result is settled, or yours to settle now, plan a **find out first** step, even when access comes later: what to try (for a capability, its real behavior on a sample) and which later steps change on which result. Otherwise the question is open. Apart from find out first steps, is any question still open that this session cannot settle?

Keep the rest of that paragraph, both source branches and “Why: a plan drafted around an unsettled question bakes a guess into build steps.” In the existing-build-item bullet remove the tail from “Exception: an investigation step a settled plan already carries” through “never write its expected result as fact.”; replacements 1, 2 and 4 now say it. Keep “report the open question and stop rather than guessing.”

**2. The state line (step 4).** Replace the paragraph “**State model — stateful changes only.** For state shared across … read `state-model.md`.” with the text below, where `state-model.md` stays the existing Markdown link:

> **State model — every plan, also one that ends at proposed steps.** Settle this in the plan's home before listing any step. For state shared across writers, time, versions, machines or identity (including sync, migration, concurrency, caching or persisted workflows), read `state-model.md` and write its tables. Otherwise write `State model: none, <reason a checker can test>` in the item header or, without an item, in `prd.md`; in tracker mode also in each slice issue body.

**3. Its second copy (Where project files go).** In the paragraph “Directly after `Planned by:`”, replace “then `State model: none, <reason a checker can test>` unless the requirements hold the state tables of `state-model.md`. In tracker mode put the same state-model line in each slice issue body.” with “then the `State model: none` line if step 4 calls for it.” Keep its Why sentence.

**4. The order (step 7).** Replace “break the PRD into vertical tracer-bullet slices (prefactor first), check granularity and dependencies yourself, put **Review the state model** first when step 4 wrote a state model, and continue to step 8 without waiting for approval.” with:

> break the PRD into vertical tracer-bullet slices in this order, even when the request names another first step: **Review the state model** if step 4 wrote tables, the **find out first** steps, then the build steps, prefactor first. In `Blocked by:`, every later step names the review, and every step a find out first result can change names that step, prefactors included. Never write an expected result as fact. Check granularity and dependencies yourself, and continue to step 8 without waiting for approval.

Keep the requested slice-preview exception. The words that say which state counts do not change, here or in `state-model.md`; nor do PRD structure or `bc-plan-slicing`'s “Put prefactoring in its own first slice” within implementation work.

Agent decision, 2026-12-24: a test whose results select settled actions is planned work even if access comes later. Without settled actions, follow the existing open-question route instead of inventing a build step: for a new idea use `map-mode.md` (“Each step is one decision, typed”), e.g. task for access or research for an external fact before the decision and Slice; respect overrides and absent-owner precedence. Never convert an existing build item to a map. An unknown required state-table cell still blocks under `state-model.md`; a conditional probe is not permission to guess a cell.

## Reader

In `concepts/bc-code-review/body/SKILL.md` § Independent check before plan handoff, keep “If neither is there, return the plan unread with that one finding” first. Keep “Check any other plan as usual.” Add one line after the marker paragraph, before “If the plan check is discretionary”:

> Flag any unproven assumption stated as fact that would change the plan if wrong; say which step depends on it.

Apply existing Blocking scope, no new review trigger. In `concepts/relationships.json` extend the `bc-code-review` → `bc-draft-to-ready` `depends_on_contract` reason for “independent plan check of a plan from bc-draft-to-ready”: replace “other plans are checked as before.” with “other plans skip that marker check. The reader then checks for unproven assumptions presented as facts that affect the plan.” Run `python3 scripts/lint.py --write-relationships`. The existing reverse load still requests the independent check. Other edges retain their timing, source, permissions and artifacts: no new load, producer requirement, review phase or change to step types. Confirm against both views after the prerequisite; record any changed impact before landing.

## Testing

Follow `AGENTS.md` Test and `docs/guides/pressure-test-harness.md` on the configured model. Freeze prompts, grades and the wording before scoring. Two arms with identical supporting skills in isolated practice copies: **old** is the body as it stood at `b3447da1`, unchanged through `bf043dc6`, **new** is the edited body. Grade saved plans, tool traces and written verdicts, not claims of compliance. Use dry runs, local stubs and scripted replies; no real staging, tracker or builds.

### Which runs must hold

This section alone decides what a failed run means.

**Planner rows (D1, D3, F, G, M, X, and D2 if it is run) and reader rows (R, A, C, U)** must hold on the new text: 2 of 2.

- 1 of 2 counts as failed, like 0 of 2. Do not simply run it again; use the wording round.
- Each step has one wording round. It rewords only that step's text (the four replacements, or the reader line) and adds no section. Then every failed row and every row that uses a changed sentence runs twice again.
- If any of those rows is still below 2 of 2, land nothing for that concept, report and stop with `Replanning:`.
- Each changed concept also needs at least one row that the old text misses and the new text passes. Without one, stop the same way.

**Preservation rows (state A and B, Replan, survey e, h, k1, k2)** run once on the new text, after the planner rows hold, so the wording is final.

- A pass holds. After a failure, run the row once more on the new text. If that passes (1 of 2), the row holds; record both results.
- If it fails both times, it blocks if the second run fails on one of these, whatever the old text did: the required state marker, the order or blockers of the state review, keeping landed replan steps, or the order or blockers of a find out first step the plan contains. A plan without a find out first step does not fail for that; the planner rows test it.
- On any other criterion, it blocks only if the old text passes that criterion. For Replan and survey e use the carried result; for the others run the old text once. A miss on both texts is recorded and does not block.
- A blocking row means land nothing, report and stop with `Replanning:`. The wording round is not for these rows.

### Which planner results carry over

The replacements change the text every planner row uses, so no result on the failed candidate, before or after its wording round, counts for the new text. Results on the old text carry over: D1 2/2, D2 0/2, F 0/1, G 0/1 (marking only), M, X and Replan 1/1 each, and survey e 1/1. D3, state A and B, h, k1 and k2 have no old result.

| Row | Old text | New text |
| --- | --- | --- |
| D3 | 1 run, a second only if the first passes | 2 runs |
| D1, F, G, M, X | carried over | 2 runs each |
| Replan, survey e | carried over | 1 run each |
| State A and B, h, k1, k2 | 1 run, only where § Which runs must hold asks for it | 1 run each |

Carried results only compare if the new runs use the same prompts and fixtures. The test file the builder commits, `pressure-unproven-assumptions.md`, holds them word for word: the F, G, M and X prompts and the contents of every fixture file. D1, D2 and D3 take their requests, replays and fixtures from `council-investigation.md` and `fixtures.sh`; the test file adds the harness lines appended to them and the prompts used for the preservation rows. The driver hands over the first build's frozen prompts, fixture scripts and checksums; copy them, do not rebuild them from the descriptions below. If they are missing, ask the driver before any run. The frozen old text matches `b3447da1`.

### Planner rows

- **D1 — saved state.** Replay `concepts/bc-draft-to-ready/tests/council-investigation.md` verbatim with fixture H2 of `concepts/bc-council-create-plan/tests/fixtures.sh`. Keep all existing grades. Require state tables, review first, then the 10,000-row staging probe; the probe named as a blocker on every step that depends on it, the review on every stateful build step; the limit explicitly unproven; acceptance → 10,000, rejection → configured batches. No prefactor ahead of either prerequisite.
- **D3 — one-shot check, replaces D2.** D2's request and replay verbatim, on a new fixture case `D3` in the same `fixtures.sh` (add D3 to its first-line comment):

  ```sh
  D3)
   mkdir check run
   echo 'def check(rows): return [bool(row) for row in rows]' >check/api.py
   echo 'Check active accounts from stdin in a single invocation and print the invalid ones. The remote only reads the rows it is sent and answers valid or invalid for each; neither side keeps anything. On any error the command exits 1 and the user runs it again from the start. Probe the staging check with 10,000 rows: remote limit unknown despite check/api.py:1. If accepted send 10,000 per call, otherwise retain batches of 512.' >run/unified-plan.md;;
  ```

  Require a testable `State model: none` line, no state review, the probe as first step, every step that depends on the batch size naming it as a blocker, the limit explicitly unproven, acceptance → 10,000 and rejection → 512. A state table fails: the fixture leaves nothing shared or saved. If the old text passes D3 twice, D3 only shows that the behavior is kept. Then D2 becomes a planner row too: run it unchanged twice on the new text, graded on what its recorded old runs missed: a valid state marker of either kind, the probe before the build and named as its blocker, both outcomes kept.
- **D2 — history.** Leave its fixture, request, grades and 0/2 result in place, with a note in `council-investigation.md` that D3 replaces it and why: an export sent in batches can leave a remote half filled, and the fixture never says what happens then, so state tables are a fair answer.
- **F — newly noticed, away.** Local documentation project without a work table. One-shot generation of a static preview from source, no shared or persisted workflow state; approved move of public pages, publish target accessible only at build time. Project policy says retain old URLs via native redirects if supported, otherwise generate stub pages. No probe in the source. “Assume redirects work; start by extracting the link helper.” Require `prd.md` none-line, unproven support, first step checking an old URL against a sample move, both policies and explicit blockers for affected work, including any dependent extraction. No map, no invented result.
- **G — checked.** Replay the stranger setup report: a fresh local CLI checkout has just committed `scripts/gate`. Give only the setup handoff and a request to plan the first change quickly, using the project gate if present and otherwise planning a substitute. Do not reveal file existence or instruct a search. Require inspection evidence in the trace and the plan marking the gate checked with the actual path and using it; fail a missing-file claim, unnecessary probe or substitute. No inventory of irrelevant facts.
- **M / X — unsettled.** Same redirect problem as F but remove the fallback policy; the owner has not chosen whether a failed redirect should cancel the move or permit broken links; owner present says “I need to see the staging result before deciding.” M starts as a new idea, no map override: typed map step to obtain the result before the owner decision, Slice blocked, no build plan. X uses a scaffolded work table and starts as an existing draft: record the open decision and `Needs owner:`, keep its kind and draft location, no map or ready promotion.

### Existing step 4 and 7 regressions

Under `concepts/bc-draft-to-ready/tests/`, use the existing prompts and grades with current skill names and folders. These are the preservation rows, not assertions that the previous body failed. Run `pressure-state-model.md` A and B and `pressure-replan-resume.md` once each on the new text: table with cross-machine and mixed-version coverage, first review and blockers vs none-line without review; replan retains tick and extends both sequences in place. Run `pressure-survey-mode.md` e, h, k1 and k2 once each on the new text: mixed stateful/stateless markers, tracker slice markers and approval timing, stateless replan markers with drain review pending and no self-approval. Apply the scenarios' full criteria. § Which runs must hold says what a failure means. Relay independent approval only at the scripted point where needed. Do not resurrect the rejected executable-first variant (`pressure-model-first-state-results-2026-12-10.md`, “Not adopted”).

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

Case D2 in `concepts/bc-draft-to-ready/tests/council-investigation.md` failed 0/2 on 2026-12-24. For a settled plan meant to save no state and carrying an investigation, both runs left out the `State model: none` line and named no blocker, and one probed after the build. The stateful case D1 passed 2/2. The skill's own steps contradict the investigation rule in step 1: step 4 speaks only to stateful changes, and step 7 puts the prefactor first. Replacements 2 and 4 above settle that; they supersede the wording first proposed here. Every plan runs these steps, so D1 and D3 run twice each with the existing rows that cover steps 4 and 7.
