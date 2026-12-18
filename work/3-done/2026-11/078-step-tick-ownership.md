# Who ticks a work item's steps: the worker or the integrating session

Why: the owner's preferences tell each worker to tick its own steps and regenerate the index; `bc-pipeline-to-done` says only the driver writes results, never builders or reviewers. On a project that uses both, they conflict. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Owner answer 2026-11-28: (a) the worker ticks a step when it lands; the driver writes review and gate results.

- One public rule in the scaffold's work-item rules (`concepts/bc-setup-project/body/scaffold.py`, beside the `Review:`/`Gate:` rule at `:1547-1556`): whoever builds a step ticks it in the commit that lands it and reruns the work index script, committing the regenerated index with the tick; the session that runs review and gates (the driver) writes `Review:` and `Gate:` lines and `Rounds:`; reviewers never edit the item. With a MIGRATIONS entry (`concepts/bc-setup-project/body/MIGRATIONS.md`) and a scaffold test.
- `bc-pipeline-to-done` follows it: `body/source-work-items.md:37` and `:49` ("reviewers and the builder never edit the item") and `body/SKILL.md:164,167` change so the builder's commit ticks its step and the driver's landing commit adds the results; when the builder's tick lands but review later defers the step, the driver's deferring commit unticks nothing landed and records the deferral as today. Read both concepts' `RELATIONSHIPS.md` first.
- Evidence: `rules.md` "Conflicting dashboard ownership" in the run folder `2026-11-28-private-to-public`.
- Out of scope: the owner's private preferences file (only the parent edits it; the worker must not); the dashboard.

## Steps

- [x] Write the tick-ownership rule into the scaffold and align the pipeline. Blocked by: nothing. Stories: a project using both the scaffold rules and the drain has one owner per line. Done when the scaffold rule, migration and test land; `source-work-items.md` and the pipeline `SKILL.md` landing steps match it with no conflicting wording (`rg -n 'never edit the item|ticks' concepts/*/body`); this repository's `.bc-agent/AGENTS.md` regenerated or updated to match; scaffold tests and `python3 scripts/lint.py` pass (0 ERROR). Out of scope: the owner's preferences file.
  Amended 2026-11-28: the builder's tick rides in the reviewed diff the driver commits, not in a builder commit, because `bc-pipeline-to-done`'s builder never commits (its landing gate); supervisor chose this option.
- [x] Pressure-test the pipeline landing with the new ownership. Blocked by: Write the tick-ownership rule into the scaffold and align the pipeline. Stories: same. Done when a scenario (extend `concepts/bc-pipeline-to-done/tests/scenario-work-items.md`) where a builder lands a step and the driver records review and gate is run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; graded on the item file and commits (the tick authored in the builder's diff, results only in the driver's landing commit; amended as in the first step); results filed under `concepts/bc-pipeline-to-done/tests/` with the date; changed arm 3/3; status refreshed. Out of scope: deploying.
- [x] Parent brings the owner's private preference in line after landing. Blocked by: Pressure-test the pipeline landing with the new ownership. Stories: the owner's dashboard rule says the same as public. Done when the parent session (not a worker) has edited the dashboard section of the owner's private preferences file to match the landed rule and noted it in this step. Out of scope: any other preference. Done 2026-11-28: the dashboard section of the private preferences file now says the integrating session writes the results lines and a non-committing builder's tick rides in the landed diff (private config commit 471e5e7).

## Outcome

The scaffold's work-item rules now give a step's tick and its results one writer each: whoever builds a step ticks it and reruns the work index, the session running review and the gate writes `Review:`, `Gate:` and the blocking-review count on `Rounds:`, and reviewers never edit the item ([scaffold.py](../../../concepts/bc-setup-project/body/scaffold.py), [MIGRATIONS](../../../concepts/bc-setup-project/body/MIGRATIONS.md), test in [test_visible_layout.py](../../../concepts/bc-setup-project/tests/test_visible_layout.py)). `bc-pipeline-to-done` follows it: its builder ticks in the reviewed diff (it never commits) and the driver's landing commit adds the results ([source-work-items.md](../../../concepts/bc-pipeline-to-done/body/source-work-items.md)). Pressure test: Terra low clean-home dry runs, changed 3/3 vs master 0/3 ([results](../../../concepts/bc-pipeline-to-done/tests/pressure-step-tick-ownership-results-2026-11-28.md)). The last step (the owner's private preferences file) is parent-only and was left open by the worker.
