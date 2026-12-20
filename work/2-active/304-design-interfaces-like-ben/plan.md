# Powerful simplicity: Ben's opt-in design stance, and the universal parts into bc-design

Why: People want to ask "What would Ben think of this interface?" or "Build this in Ben's design language", and the owner wants that stance by default for his own work. A council found the first draft ("Selective Generosity") was built on a misreading (large scale), kept plain usability in an opt-in skill where ordinary users never get it, and missed the owner's strongest preference: remove before hiding. Agents also keep adding interface elements nobody asked for, and `bc-design` has no check against that.
Done when: every step below is ticked. `bc-design` carries the universal parts and the anti-accretion report. `bc-design-powerful-simplicity` is deployed with the memo's structure, every E/C/A candidate has exactly one home, and every pressure scenario in requirements § 4 holds 2 of 2 with the change. The owner's standing opt-in names the new skill.
Stage: next
Blocked by: nothing
Kind: concept
Source: Owner interview and "Selective Generosity" draft (2026-12-20), then a three-advisor council with an owner grill between passes and a three-school deep dive (2026-12-20): [research folder](../../../docs/research/2026-12-20-powerful-simplicity/README.md).
Who else runs this: a photo editor (dense comparison grid stays dense; one photo opened for captioning gets the stage; returning restores the place); a command-line tool (the result prints first, the trace sits behind a flag, no new option is minted for an incidental choice); a first-time tax form (stop condition: everything needed is visible and labelled, nothing deferred).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: agents designing in Ben's style without a usable stance, and every user missing return-state, consequence-visibility and anti-clutter checks → additions inside bc-design's existing files (extend principles before adding), one new concept folder replacing an unpublished draft, and paired pressure tests; no new script or mechanism
State model: none, instruction text only; no state is persisted or shared
Settled:
- 2026-12-20: Keep general design fundamentals and verification in `bc-design`; the new skill supplies a stance, not a house style; preserve project requirements, accessibility and platform conventions.
- 2026-12-20: An explicit private standing preference counts as opt-in. Installation, a name match or an ordinary design request alone does not. The user can opt out per task. A critique never edits.
- 2026-12-20 (council and owner): name `bc-design-powerful-simplicity`, "Ben" in description and examples (answers 1c, 7f); scale dropped (2); remove before hiding before cluttering (5); power in layers (3); expressed user preferences first, new settings only when users genuinely differ (6a); all 29 school candidates adopted. Details: [owner-answers.md](../../../docs/research/2026-12-20-powerful-simplicity/owner-answers.md).
Open questions: none

## Steps

- [ ] **bc-design: universal additions.** Blocked by: nothing. Stories: requirements § 1.
  Done when:
  - Every bullet of requirements § 1 is present in `concepts/bc-design/body/` (SKILL.md Frame and checklist, principles.md, existing-app.md, new-work.md), extending the named principle where the memo says one partly covers it.
  - No paragraph of 40+ words repeats another concept body (lint).
  - `concepts/bc-design/CONCEPT.md` records the change under a dated design-decisions entry citing the research folder.
  - `concepts/bc-design/tests/scenario.md` gains scenarios (a) and (c) from requirements § 4.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: the anti-accretion report (next step); restyling or rewording unrelated principles.
- [ ] **bc-design: anti-accretion report.** Blocked by: bc-design: universal additions. Stories: requirements § 2.
  Done when:
  - SKILL.md § Report requires the added-elements list with the three marks, and "neither" items are removed or listed as proposals.
  - The delegation paragraph tells a reviewer to build the list from the diff and captures.
  - A `depends_on_contract` or `adapts` edge from `bc-design` to `bc-minimal-solution-ladder` is in `concepts/relationships.json`, with views regenerated (`python3 scripts/lint.py --write-relationships`); `bc-code-review`'s Spec check is read and any overlap is noted in CONCEPT.md.
  - Scenario (b) is added to `tests/scenario.md`.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: changing `bc-minimal-solution-ladder` or `bc-code-review` bodies.
- [ ] **New concept: bc-design-powerful-simplicity.** Blocked by: bc-design: universal additions. Stories: requirements § 3.
  Done when:
  - A new concept folder, bc-design-powerful-simplicity, exists under `concepts/` with `CONCEPT.md` (status frontmatter `deployed: no`, provenance citing the research folder and the three schools' primary sources, and the candidate-to-home table covering E1–E9, C1–C10, A1–A10 once each across both skills), `body/SKILL.md` following the memo outline and requirements § 3 items 1–12, and `tests/scenario.md` with scenarios (d)–(h).
  - A `loads` edge from the new concept to `bc-design` is in `concepts/relationships.json` and views are regenerated.
  - `index.md` lists it and `concepts/public-skills.json` is regenerated (`--write-public-skills`).
  - The old draft text exists nowhere in `concepts/`.
  - `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: deploying (last step).
- [ ] **Pressure tests.** Blocked by: bc-design: anti-accretion report; New concept: bc-design-powerful-simplicity. Stories: requirements § 4.
  Done when:
  - Scenarios (a)–(h) run without and with the changed concepts on the configured pressure model, the without-arm blind per AGENTS.md § Test (concept and skill directories hidden, prompt worded without the concept name, transcript searched for reads of the concept path).
  - Grading uses the produced artifacts: files, diffs, captures and reports.
  - With the change every scenario holds 2 of 2; for (b) the blind arm visibly adds at least one unrequested element, or the scenario is reworked until it does.
  - Failures are tuned in the body per AGENTS.md § Tune and rerun.
  - Results go in `concepts/bc-design/tests/pressure-universal-and-accretion-results-<date>.md` and `concepts/bc-design-powerful-simplicity/tests/pressure-results-<date>.md`.
  - Both concepts' frontmatter is updated and `python3 scripts/lint.py --write-status` is run.
  Out of scope: live multi-agent runs.
- [ ] **Deploy and point the opt-in at it.** Blocked by: Pressure tests.
  Done when:
  - The new concept's `deployed: yes` is set and `scripts/deploy-local-skills.py` has run, so the skill resolves from `~/.agents/skills/`, `~/.pi/agent/skills/` and `~/.claude/skills/`.
  - `docs/guides/harnesses.md` names its deploy targets.
  - The owner's private visual preference (`visual.md` under the private preferences folder) names `bc-design-powerful-simplicity` instead of `bc-design-interfaces-like-ben`.
  - `CHANGELOG.md` has an `[Unreleased]` line, `.bc-agent/log.md` has one entry, and `python3 scripts/lint.py` reports 0 ERROR.
  Out of scope: tagging a release.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s per five dry runs; these are live single-agent runs, so unknown) | 1 batch of 32 runs (8 scenarios × 2 arms × 2), plus reruns only for tuned scenarios | paired arms and the 2 of 2 bar | all scenarios together once the three build steps land | review the three build diffs |
| Local full gate (about 7 min) | 1 | lint and relationship views touched | after the pressure step's frontmatter update, before deploy | draft the CHANGELOG and log lines |

## Notes

- Requirements: [requirements.md](requirements.md). Council memo (authority for each section's contents and each candidate's home): [council-memo.md](../../../docs/research/2026-12-20-powerful-simplicity/council-memo.md).
- The first two steps both edit `concepts/bc-design/body/SKILL.md`: one writer, in order. The new concept is independent of the anti-accretion step and can be built beside it in another worktree.
- The work item keeps its original slug for the dashboard and `work/order.md`; the skill it produces is `bc-design-powerful-simplicity`.
- The old name `bc-design-interfaces-like-ben` was never deployed or published; only the owner's private visual preference names it (last step).

## Outcome

<Filled when the item is finished or dropped.>
