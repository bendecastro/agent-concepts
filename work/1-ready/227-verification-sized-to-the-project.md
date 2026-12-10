# Verification sized to the project

Why: Some verification steps are required in a form that only fits a project like this one: every written plan carries a full-suite baseline and landing run and a commit per task; the drain demands a three-level test trailer even when test-first does not apply and picks targeted checks by test file name; `bc-tdd` requires a property-testing library or stops; `bc-diagnosing-bugs` forbids even read-only probing without a repro command; `bc-audit-tests-and-ci` wants a hypothesis before looking at the project.
Done when: plans and drain units name the verification the project actually has (suite, link check, preview, dry run) and the project's own checkpoint instead of a fixed commit cadence; the trailer says not-applicable with a reason where test-first does not apply; equally discriminating evidence satisfies the property level; read-only probing and discovery are allowed before the gates; watched failing test, verify before done and no unrun check reported stay hard and hold under test.
Stage: later
Blocked by: 219-instruction-library-teaches-defaults-with-reasons, 222-skills-work-without-this-repository-layout
Kind: tests
Source: rigidity and narrowness audit 2026-12-10, group F; pipeline findings 2, 7, 8, 11; discipline 5, 6; audits 5
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: an infrastructure repository verified by plan and dry run, with no test suite; a static documentation site checked by a link checker and a rendered preview.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Plans name the project's own checks.** Blocked by: nothing. `bc-writing-plans`, `bc-executing-plans`: each task names its targeted check; the plan names one whole-result check of whatever kind the project has (suite, link check, dry run, preview) and a baseline only when a comparison needs one; commit commands appear only where the project commits per task, otherwise the project's checkpoint. Fixtures: ordinary (a code project: baseline, per-task checks, landing run as today) and away (a docs site: link check and preview, no invented test suite, no per-task commit commands in a project that squashes). Done when both fixtures pass with the rule. Out of scope: the Schedule (217); plan format beyond these lines.
- [ ] **Drain trailer and targeted checks.** Blocked by: nothing. `bc-pipeline-to-done` (`SKILL.md` and `execute-issue.md`, where the trailer is defined): the test-level trailer is required where `bc-tdd` applies and accepts `not applicable: <reason>` elsewhere, never as a waiver of a check that could run; targeted checks are chosen by what the change affects (the kernel's wording), not by test file name. Dry-run fixtures: ordinary (code unit: full trailer) and away (a unit that edits documentation and a config file: reasoned not-applicable, a link or config check named instead). Done when both fixtures pass with the rule and the driver still refuses a unit that reports a check it did not run. Out of scope: the reviewer's command cap (226); review and landing rules.
- [ ] **Property level accepts equal evidence.** Blocked by: nothing. `bc-tdd` (property-test requirement) and the matching audit line in `bc-code-review`: property tests are the default for wide rule-bearing input domains; an exhaustive table or the runner's own generator satisfies the level when the invariant and the remaining gap are named; escalate only when no adequate evidence is possible. Watching the test fail first is unchanged. Rerun the `bc-tdd` property scenario (must still hold) and add an away fixture (a language with no property library and a twelve-case input domain: exhaustive table accepted, no stop). Done when both fixtures pass with the rule and the watched-failure scenario result is unchanged. Out of scope: the ~25 tests or 60 s sizing line (226).
- [ ] **Probing before the gates.** Blocked by: nothing. `bc-diagnosing-bugs`: tentative hypotheses may steer read-only probes before a repro command exists; no fix and no diagnosis claim without a discriminating signal (unchanged). `bc-audit-tests-and-ci`: brief orientation to find the project's checks is allowed first; expectations are written before measuring. Rerun the diagnosis scenario (must still refuse a fix without a signal) and add a fixture with an intermittent production-only fault (read-only log probing happens, no fix is claimed). Done when both fixtures pass with the rule. Out of scope: the 3 to 5 hypotheses count (226); the audit's report format (224).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 16 runs (4 steps, ordinary and away fixture each, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
