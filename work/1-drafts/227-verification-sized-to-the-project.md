# Verification sized to the project

Why: Some verification steps are required in a form that only fits a project like this one: every written plan carries a full-suite baseline and landing run and a commit per task; the drain demands a three-level test trailer even when test-first does not apply and picks targeted checks by test file name; `bc-tdd` requires a property-testing library or stops; `bc-diagnosing-bugs` forbids even read-only probing without a repro command; `bc-audit-tests-and-ci` wants a hypothesis before looking at the project.
Done when: plans and drain units name the verification the project actually has (suite, link check, preview, dry run) and the project's own checkpoint instead of a fixed commit cadence; the trailer says not-applicable with a reason where test-first does not apply; equally discriminating evidence (exhaustive table, the runner's own generator) satisfies the property level; read-only probing and discovery are allowed before the gates; watched failing test, verify before done and no unrun check reported stay hard and hold under test.
Stage: later
Blocked by: 219-instruction-library-teaches-defaults-with-reasons
Kind: tests
Source: rigidity and narrowness audit 2026-12-10, group F; pipeline findings 2, 7, 8, 11; discipline 5, 6; audits 5
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: an infrastructure repository verified by plan and dry run, with no test suite; a static documentation site checked by a link checker and a rendered preview.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **Plans** (`bc-writing-plans`, `bc-executing-plans`): per-task targeted checks plus one whole-result check of whatever kind the project has; commit commands only where the project uses task commits.
- [ ] **Drain** (`bc-pipeline-to-done`): trailer accepts a reasoned not-applicable; targeted checks found by what the change affects (the kernel's wording), not by file name.
- [ ] **Property level** (`bc-tdd`, `bc-code-review` audit line): prefer property tests for wide rule-bearing domains; accept equally discriminating evidence with the invariant and remaining gap named; escalate when no adequate evidence is possible.
- [ ] **Diagnosis and audit order** (`bc-diagnosing-bugs`, `bc-audit-tests-and-ci`): tentative hypotheses may steer read-only probes; no fix and no diagnosis claim without a discriminating signal; expectations written before measuring, not before discovering the project.
- [ ] **Tests.** Rerun the affected `bc-tdd` and diagnosis pressure scenarios (they showed the rules help; the cores must still hold); away fixtures: infrastructure repository and docs site.

## Outcome

<Filled when the item is finished or dropped.>
