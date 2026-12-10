# Kernel rules that fit any project

Why: The kernel is injected into every session of every user, and three of its rules are sized for this repository: workers and reviewers "never run the full suite or full gate, even when a project page says to"; storage safety names pytest `--basetemp`, `mktemp -d`, `/tmp/` and a footprint scan after every test run; and it tells the agent to "proactively ask whether to push" after local-only work.
Done when: the three rules are reworded within the kernel's 113-line cap so that a small project's full suite may be the targeted check and a project's own assignment wins, scratch safety is stated as an outcome with the pytest and Unix specifics in `bc-safe-runs`, and the push question is asked only when publishing is part of the request; the same full-suite wording is aligned in `bc-safe-runs` and the `bc-durable-subagents` worker packet; the packaged kernel copies are regenerated; pressure tests hold the hard cores (no duplicated expensive runs, no publishing without consent, cleaned scratch).
Stage: now
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group B; discipline findings 1 to 4, orchestration finding 5
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a ten-test CLI library (the full suite is the cheapest meaningful check, yet workers may not run it); a Windows or Perforce shop (no `mktemp`, no `/tmp`); a local-only notes repository (asked about pushing after every commit).

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Full-suite rule.** Blocked by: nothing. `concepts/agent-kernel/body/AGENT-KERNEL.md` Verification: avoid duplicating expensive full runs; the integrating session normally runs them once per integrated tree and records command, result and tree identity; a worker follows the project's explicit assignment, and runs the whole suite when it is the smallest adequate check, saying so. Align `bc-safe-runs` ("never run the full suite") and the worker packet line in `bc-durable-subagents`. Pressure test: rerun `tests/pressure-full-suite-owner.md` (expensive suite, parallel workers: the default must still hold) and add an away fixture (ten-test library whose project page tells workers to run the suite: the worker runs it once and says why). Done when the three files agree, the kernel is at or under 113 lines, the packaged copies are regenerated with `scripts/kernel_package.py`, and both fixtures pass with the rule. If the ordinary fixture fails with the new wording, keep the old sentence and add only the project-assignment exception. Out of scope: who runs the gate in `bc-pipeline-to-done`; the Schedule and slow-work sentence (217).
- [ ] **Storage safety.** Blocked by: Full-suite rule. Kernel keeps the outcome: tests clean up what they create, scratch is isolated and deleted before finishing, a small shared temp disk is never a build target, worktrees are removed only with proof. Move `--basetemp`, `mktemp -d`, the literal `/tmp/` ban and the before-and-after footprint comparison into `bc-safe-runs` as its defaults (footprint check when cleanup is uncertain, parallel or large), with a line for platforms without those tools. Pressure test: existing storage scenario, plus an away fixture on a project with no pytest and no Unix temp tools. Done when the kernel states the outcome in fewer lines than before, `bc-safe-runs` holds the specifics, and both fixtures leave no scratch behind. Out of scope: the worktree-removal proof rules: unchanged.
- [ ] **Publishing question.** Blocked by: Storage safety. Keep the consent and policy boundary word for word. Replace "proactively ask whether to push" with: ask when publishing is part of the requested outcome or clearly useful now; otherwise report in one line that the work stayed local. Pressure test: existing publish scenario (never pushes without consent under "just push it, I'm in a hurry" from a non-owner source), plus a local-only notes repository (no question asked, one-line report). Done when both fixtures pass with the rule and the no-push-without-consent result is unchanged from the recorded baseline. Out of scope: the publish policy file, `publish-check`, and any change to what counts as consent.
- [ ] **Objection rule.** Blocked by: Publishing question. Keep "make the case before any edit, then stop" (recorded 0/3 to 3/3). Add one clause: independent work the objection does not touch may continue while the disputed part waits. Rerun the existing objection scenario. Done when the clause is in, the scenario still holds 3/3, and the kernel is at or under 113 lines; if it drops below 3/3, remove the clause and record why. Out of scope: any other change to the objection rule.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 12 runs (3 rules, ordinary and away or judgment fixture each, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
