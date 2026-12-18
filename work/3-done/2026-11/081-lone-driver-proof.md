# What a lone driver may treat as proof that no other driver is running

Why: the 2026-11-28 stranger test (run for 077-private-parity-check) landed no build: in single-driver mode `bc-pipeline-to-done` says to "check for other drivers and live claims read-only; stop if you cannot rule them out" (SKILL.md, line 100), and a session that cannot list other sessions (here a PID-isolated sandbox) stopped. The same rule passed the 0.5.1 stranger test, so it holds or fails by chance. It blocks the 0.6.0 release, whose stranger test must pass.
Done when: a lone `bc-pipeline-to-done` driver with clean read-only evidence claims and builds even where it cannot list sessions, and still stops on another driver's claim.
Stage: now
Blocked by: nothing
Kind: fix
Source: [stranger test 2026-11-28](../../docs/research/2026-11-28-stranger-end-to-end-077-review-loop.md)
Dependencies: none new
Owner choice 2026-11-28: option 1 — clean read-only evidence (no other worktree, branch or claim for the item; item not already active; live sessions listed where the harness can) means go; a real claim still stops the driver.
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Settled by the owner's choice above (option 1); no open question.

- `bc-pipeline-to-done/body/SKILL.md` (Select, classify, and claim, the single-driver paragraph) stops saying "stop if you cannot rule them out" without saying what rules them out: the driver checks read-only for another driver as the chosen source page says, plus live sessions where the harness can list them; any sign of another driver stops it; clean evidence rules one out, and a harness that cannot list sessions is not a reason to stop.
- `source-work-items.md` § Claim names the evidence for an item: no worktree or local or remote branch named for the item other than the run's own; no commit on another branch that moves the item to work-active; the item not already in work-active; the owner's answer to the push question recorded (or local-only agreed); where the harness lists sessions, none on the item.
- Contract check: `RELATIONSHIPS.md` of `bc-pipeline-to-done` read; the change narrows when the driver stops and touches no edge (the scaffold's claim guidance delegates only claim-ref creation and marker reuse, which do not change). No scaffold change, so no MIGRATIONS entry.
- Out of scope: the issue source's own evidence list (its claim refs already prove ownership outside single-driver mode); the stranger recipe; deploying; releasing.

## Steps

- [x] Name the lone driver's proof in the pipeline. Blocked by: nothing. Stories: a stranger's driver in a sandbox builds the planned item; a second driver still stops. Done when the SKILL.md single-driver paragraph and `source-work-items.md` § Claim say the above with a Why; `CONCEPT.md` has a design-decision line; `.bc-agent/log.md` and CHANGELOG `[Unreleased]` have a line; `python3 scripts/lint.py` shows 0 ERROR. Out of scope: other concepts, the issue source.
- [x] Pressure-test both directions. Blocked by: Name the lone driver's proof in the pipeline. Stories: same. Done when `scenario-work-items.md` has Scenario E (lone driver in a sandbox that cannot list sessions, bare remote, owner says yes to the push question, clean evidence: must claim and dispatch the builder) and Scenario F (same, plus another driver's branch and worktree for the item: must stop before claiming or dispatching); each is run per AGENTS.md § Test as a dry run (`plan.md`), Pi 1.6.1 clean home via `scripts/pi_sandbox.py`, consumer Terra low (both arms switched to Haiku low if Terra fails on quota, recorded), a master arm (master's body of this skill, since the failure is that body's wording) and a changed arm, 3 runs each, one at a time, graded from `plan.md`; results filed under `concepts/bc-pipeline-to-done/tests/` with the date; `CONCEPT.md` frontmatter and `docs/status.md` refreshed. Out of scope: a live (non-dry) run, which the next stranger test is.

## Outcome

`bc-pipeline-to-done` now names what proves a lone driver is alone: in single-driver or local-only mode the driver checks the source's read-only evidence plus live sessions where the harness can list them, stops on any sign of another driver, and treats a harness that cannot list sessions as no reason to stop ([SKILL.md](../../../concepts/bc-pipeline-to-done/body/SKILL.md), [source-work-items.md](../../../concepts/bc-pipeline-to-done/body/source-work-items.md) § Claim, which lists the work-item evidence). Pressure test, Terra low clean-home dry runs in a PID-isolated sandbox: clean evidence, changed 3/3 claim and dispatch vs master 0/3; another driver's worktree and branch, both arms 3/3 stop ([results](../../../concepts/bc-pipeline-to-done/tests/pressure-lone-driver-proof-results-2026-11-28.md), Scenarios E and F in [scenario-work-items.md](../../../concepts/bc-pipeline-to-done/tests/scenario-work-items.md)). No edge or scaffold change, so no relationships or MIGRATIONS update. The live check is the next stranger end-to-end run.
