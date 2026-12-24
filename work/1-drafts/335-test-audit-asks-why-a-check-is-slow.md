# The test audit asks why a check is slow and what the run waits for

Why: `bc-audit-tests-and-ci` measures how much each check costs and how often it runs, but not why a check is slow or what the whole run waits for. It audited a browser-extension project on 2026-12-23. One day of work on the same project then found its largest savings in four places the skill does not ask about: inside the slowest tests, in checks that cannot fail on what they measure, in parts that wait for each other without needing to, and in builds from nothing. The same work showed twice that a changed gate can pass while test files are left out.
Done when: `bc-audit-tests-and-ci` asks the four questions under Settled, and the skills that set up, change or review a full gate ask for proof that the tests that ran are the tests that should have run. A comparison of the old and new audit text on that project's whole gate, as it was on 2026-12-23, shows what each addition finds. An addition the old text already finds is dropped.
Stage: next
Blocked by: nothing
Kind: feature
Source: the owner, 2026-12-24, after a session that made one project's gate faster
Settled:
- The owner, 2026-12-24: one draft that holds the evidence and the comparison test. The additions it was picked for:
  - Test audit, inside the slowest checks: split the slowest few into waiting, building, preparing and real testing.
  - Test audit, what a costly check can fail on: set its cost beside what turns it red.
  - Test audit, the longest chain: which parts must wait for each other, and what sets the time once the slowest part is fixed.
  - Test audit, a fresh copy: time a run in a new checkout as well as in a used one.
  - Gate setup and review (`bc-setup-project`, `bc-code-review`): compare the tests that ran with the full list.
  - Growth: a full gate reports when it gets much slower than before.
Open questions:
- How each addition is worded, and how the skill stays short (1,487 words today). For bc-draft-to-ready.
- Whether this is one item or two: the audit's questions, and the gate's proof and growth report. For bc-draft-to-ready.
- Whether the run-record line in `work/0-ideas.md` ("Have the scaffolded gate keep a run record") joins this item. The growth report needs such a record. For bc-draft-to-ready.
- Which second project of another kind to test on. All evidence is from one project, so the additions may fit only its kind. For bc-draft-to-ready.

## Evidence

Figures are from that project's saved logs and trial runs of 2026-12-24. The logs are private.

| Addition | What happened |
| --- | --- |
| Inside the slowest checks | The audit recorded the slowest speed test at 2.4 hours in a week. Half of its 8 minutes, 252 seconds, are fixed 6-second waits. In a second suite, a profile of one of the two longest files was idle 67 % of the time, waiting for a debug build of a helper. With the optimized build the suite took 157 instead of 233 seconds. |
| What it can fail on | That speed test takes 8 of the gate's 24 minutes. It prints times and fails only when a save is wrong, never for being slow. The skill looks for assertions that cannot fail, but does not connect them to cost. |
| The longest chain | The gate went from 67 to 24 minutes, mostly by running its parts side by side on more machines. No test was removed. The next limit was a 14-minute chain that nobody had looked at while the speed tests were slower. |
| A fresh copy | Three builds took 5.7 minutes in a new worktree and about 1 minute in used copies. Agents often work in new worktrees. |
| Proof that every test ran | The audit itself found tests that skipped themselves inside a passing gate. On 2026-12-24, reviews of a gate that hands its tests to another command found two ways to pass with tests left out: files the command did not report, and an empty file list. |
| Growth | On 2026-12-22 one change added 845 tests and about 8 minutes to the gate. Its decision record named the price, but the owner was away and saw it two days later. |

Limits of this evidence:

- The audit covered only the browser tests and the gate parts that run them. The helper suite and its builds were outside its scope.
- The gaps were found with hindsight, by an agent that spent much longer on the project than an audit does.
- No comparison has been run yet.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
