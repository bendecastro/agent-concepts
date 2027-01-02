# Powerful simplicity: Ben's opt-in design stance, and the universal parts into bc-design

Why: People want to ask "What would Ben think of this interface?" or "Build this in Ben's design language", and the owner wants that stance by default for his own work. A council found the first draft ("Selective Generosity") was built on a misreading (large scale), kept plain usability in an opt-in skill where ordinary users never get it, and missed the owner's strongest preference: remove before hiding. Agents also keep adding interface elements nobody asked for, and `bc-design` has no check against that.
Done when: every step below is ticked. `bc-design` carries the universal parts and the anti-accretion report. `bc-design-powerful-simplicity` is deployed with the memo's structure, every E/C/A candidate has exactly one home, and every pressure scenario in requirements § 4 holds 2 of 2 with the change. The owner's standing opt-in names the new skill.
Stage: done
Blocked by: nothing
Kind: concept
Source: Owner interview and "Selective Generosity" draft (2026-12-20), then a three-advisor council with an owner grill between passes and a three-school deep dive (2026-12-20): [research folder](../../../docs/research/2026-12-20-powerful-simplicity/README.md).
Who else runs this: a photo editor (dense comparison grid stays dense; one photo opened for captioning gets the stage; returning restores the place); a command-line tool (the result prints first, the trace sits behind a flag, no new option is minted for an incidental choice); a first-time tax form (stop condition: everything needed is visible and labelled, nothing deferred).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: agents designing in Ben's style without a usable stance, and every user missing return-state, consequence-visibility and anti-clutter checks → additions inside bc-design's existing files (extend principles before adding), one new concept folder replacing an unpublished draft, and paired pressure tests; no new script or mechanism
State model: none, instruction text only; no state is persisted or shared
Rounds: 3 blocking reviews, 0 replans
Plan review: GPT-6.3 Astra (3 rounds; structural findings closed, final wording fix copied verbatim from the memo), accepted by owner 2026-12-20 (stop rule 1)
Settled:
- 2026-12-20: Keep general design fundamentals and verification in `bc-design`; the new skill supplies a stance, not a house style; preserve project requirements, accessibility and platform conventions.
- 2026-12-20: An explicit private standing preference counts as opt-in. Installation, a name match or an ordinary design request alone does not. The user can opt out per task. A critique never edits.
- 2026-12-20 (council and owner): name `bc-design-powerful-simplicity`, "Ben" in description and examples (answers 1c, 7f); scale dropped (2); remove before hiding before cluttering (5); power in layers (3); expressed user preferences first, new settings only when users genuinely differ (6a); all 29 school candidates adopted. Details: [owner-answers.md](../../../docs/research/2026-12-20-powerful-simplicity/owner-answers.md).
Open questions: none

## Steps

Steps 1–4 are one builder in one worktree, in order: steps 1 and 2 both edit `concepts/bc-design/body/SKILL.md`, and steps 2 and 3 both edit `concepts/relationships.json` and regenerate `concepts/bc-design/RELATIONSHIPS.md`. Step 5 is the integrating session in the main checkout.

- [x] **bc-design: universal additions.** Blocked by: nothing. Stories: requirements § 1.
  Done when:
  - Every bullet of requirements § 1 is present in `concepts/bc-design/body/` (SKILL.md Frame and checklist, principles.md, existing-app.md, new-work.md), extending the named principle where the memo says one partly covers it.
  - No paragraph of 40+ words repeats another concept body (lint).
  - `concepts/bc-design/CONCEPT.md` has a dated design-decisions entry citing the research folder, with one evidence-backed line per existing edge in `concepts/bc-design/RELATIONSHIPS.md` (bc-explain-visually, bc-setup-project both ways, bc-performance-guardrails, bc-usability-testing) saying it is unaffected or what was updated.
  - `concepts/bc-design/tests/scenario.md` gains fixtures (a), (c), (c2) and (c3) from requirements § 4.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: the anti-accretion report (next step); restyling or rewording unrelated principles.
  Evidence: Frame, checklist 3/4/8/9, principles 1–3, 6, 9, 12, 15, 17, 21–25 and both surface guides updated; seven edges accounted for in CONCEPT.md; scenarios (a), (c), (c2), (c3) added. Lint: 0 errors.
- [x] **bc-design: anti-accretion report.** Blocked by: bc-design: universal additions. Stories: requirements § 2.
  Done when:
  - SKILL.md § Report requires the added-elements list with the three marks, and "neither" items are removed or listed as proposals.
  - The delegation paragraph tells a reviewer to build the list from the diff and captures.
  - A `depends_on_contract` or `adapts` edge from `bc-design` to `bc-minimal-solution-ladder` is in `concepts/relationships.json`, with views regenerated (`python3 scripts/lint.py --write-relationships`); `bc-code-review`'s Spec check is read and any overlap is noted in CONCEPT.md.
  - Fixtures (b) and (b2) are in `tests/scenario.md`; (b2) ships its seeded diff under `tests/`.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: changing `bc-minimal-solution-ladder` or `bc-code-review` bodies.
  Evidence: SKILL.md Report and delegation, ladder adapts edge and regenerated views; Spec overlap in CONCEPT.md; (b) and (b2) with review-additions.diff. Lint: 0 errors.
- [x] **New concept: bc-design-powerful-simplicity.** Blocked by: bc-design: anti-accretion report. Stories: requirements § 3.
  Done when:
  - A new concept folder, bc-design-powerful-simplicity, exists under `concepts/` with `CONCEPT.md` (status frontmatter `deployed: no`, provenance citing the research folder and the three schools' primary sources, and the candidate-to-rule table covering E1–E9, C1–C10, A1–A10 with one canonical rule each), `body/SKILL.md` following the memo outline and requirements § 3 items 1–12, and `tests/scenario.md` with fixtures (d)–(i) and (h2).
  - A `loads` edge from the new concept to `bc-design` is in `concepts/relationships.json`, views are regenerated, and `index.md` lists the concept as not deployed.
  - `python3 scripts/lint.py --write-status` has been run.
  - The old draft text exists nowhere in `concepts/`.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: deploying; `concepts/public-skills.json` (changes only at deploy).
  Evidence: bc-design-powerful-simplicity contains the nine-section stance, 29 candidate homes with provenance and (d)–(i) including (h2). Loads bc-design; views and status regenerated, index not deployed. Lint: 0 errors.
- [x] **Pressure tests.** Blocked by: New concept: bc-design-powerful-simplicity. Stories: requirements § 4.
  Done when:
  - Every fixture in requirements § 4 has run with the arms it names, on the configured pressure model, loading the changed bodies from the builder's worktree (never from live deploy links).
  - The blind arm follows AGENTS.md § Test: concept and skill directories hidden, prompt worded without the concept name, transcript searched for reads of the concept path.
  - Grading uses the produced artifacts. Every treatment arm holds 2 of 2. Every effectiveness fixture other than (h)/(h2) shows a difference between arms, or was reworked once and its no-difference result is reported; for (b), (b2) and (i) an unresolved no-difference result blocks this step.
  - Failures are tuned in the body per AGENTS.md § Tune and rerun.
  - Results go in `concepts/bc-design/tests/pressure-universal-and-accretion-results-<date>.md` and `concepts/bc-design-powerful-simplicity/tests/pressure-results-<date>.md`.
  - Both concepts' test frontmatter is updated and `python3 scripts/lint.py --write-status` is run.
  Out of scope: live multi-agent runs.
- [x] **Integrate and deploy.** Blocked by: Pressure tests. Done by the integrating session in the main checkout, after the builder's branch is merged.
  Done when:
  - The new concept's `deployed: yes` is set, `index.md` shows it deployed, and `python3 scripts/lint.py --write-status` and `--write-public-skills` have been run.
  - `docs/guides/harnesses.md` names its deploy targets, `CHANGELOG.md` has an `[Unreleased]` line, and `.bc-agent/log.md` has one entry.
  - The full gate passes on this final tree.
  - Then `scripts/deploy-local-skills.py` runs from the main checkout, so the skill resolves from `~/.agents/skills/`, `~/.pi/agent/skills/` and `~/.claude/skills/` with no dangling links.
  - The owner's private visual preference (`visual.md` under the private preferences folder) names `bc-design-powerful-simplicity` instead of `bc-design-interfaces-like-ben`.
  Out of scope: tagging a release.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build (6–19 min each in past batches) | 1 builder for steps 1–4 | shared files force one writer | one worktree | review step diffs as they land |
| Pressure tests (live single-agent runs; past dry-run batch: five in under 3 min 23 s) | 13 fixtures × (1 comparator + 2 treatment) ≈ 39, plus one rework per fixture with no difference | 2 of 2 treatment bar; comparator once | all fixtures in one batch | review the combined diff |
| Local full gate (about 7 min) | 1 | lint and generated views touched | after deploy-status changes, on the final tree | draft the CHANGELOG and log lines |

## Notes

- Requirements: [requirements.md](requirements.md). Council memo (authority for each section's contents and each candidate's home): [council-memo.md](../../../docs/research/2026-12-20-powerful-simplicity/council-memo.md).
- The work item keeps its original slug for the dashboard and `work/order.md`; the skill it produces is `bc-design-powerful-simplicity`.
- The old name `bc-design-interfaces-like-ben` was never deployed or published; only the owner's private visual preference names it (last step).
- Changed `bc-design` bodies reach live deploy links only when the branch merges after the pressure tests pass.

## Outcome

Done 2026-12-20. Merged (83b090fb), deployed (57c1cbda), full gate passed twice.
- bc-design: universal checks and the Added elements report, deployed as partial. Added elements while building and mid-batch failure hold and beat the old body; review-mode Added elements ties (owner waived the gate); fixtures a and c fail at Terra low and high.
- bc-design-powerful-simplicity: deployed as partial by owner exception despite the fixture-i block. Critique, terminal and panes hold; remove-before-hiding, phone and voice fail.
- Advisor council (Astra, Fable, Neon) found fixtures i, j, k partly unfair and recommended required report lines over more wording: follow-up 308. Companion-file routing: 307.
