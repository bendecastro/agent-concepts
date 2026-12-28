---
test_kind: pressure
test_status: partial # 2026-12-28 reading check: saving waits for another run (tests/reading-check-saving-2026-12-28.md); 2026-12-27 Terra low: closing recommends all and keeps check reductions out of `all`: old 0/3, final 3/3 (tests/pressure-recommend-all-strong.md); 2026-12-26 old builds and release proof: both target rows 3/3, Dispatch still missed both identity faults (tests/pressure-old-builds-and-release-proof-results-2026-12-26.md); 2026-12-26 everyday stand-in and run record: final text 9 runs on 3 projects, every planted row at or above the old text; one unplanted timing detail weaker, no text caught both pass-identity faults (tests/pressure-everyday-stand-in-results-2026-12-26.md); 2026-12-24 slow checks: fixed waits and next limiting path each missed in both home runs; 1 of 2 approved comparisons retimed a recorded checkout; 2026-12-23 recorded repeats and skips passed 2/2; unrecorded runs and same period: reading check (tests/repeats-and-skips/results.md); 2026-12-10 Terra low orientation replay: recorded and measured fixtures passed with, neither blind; older branches not rerun (tests/pressure-orientation-results-2026-12-10.md); Reader’s theme preference: reading check passed (../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-28
deployed: yes
---
# Concept: bc-audit-tests-and-ci

Owner-invoked audit of a project's tests, local gate and CI. It traces what runs,
what people wait for, and what the checks caught, missed or reported as noise.
It proposes changes but never makes them. It works from records across stacks;
production monitoring is outside scope, and no checks means a setup handoff.

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. It sits before the expectations, which can be the first write. [Reading check](tests/reading-check-saving-2026-12-28.md).

- **Count invocations and verify execution.** A stage duration hides how often people and agents run the same check elsewhere. Compare recorded totals, not assumed time saved: runs may overlap or cover different revisions. A passing job proves neither that every test ran nor that a conditional skip fired; check the test outcomes.

- Reader’s theme preference: reading check passed. [Evidence](../bc-audit-performance/tests/reading-check-theme-preference-2026-12-10.md).

- **Standalone HTML is the decision-brief default (2026-12-10).** Use the reader’s requested theme or keep dark HTML as the ordinary look; accessibility, a format request or a short result can justify another format. The evidence and hypotheses comparison and the owner pick still apply. The shared wording was pressure-tested in the performance and architecture skills, not rerun here.

- **Gate lessons (2026-12-09).** Audit failure paths and freshness rules from run records and diffs. The four lenses are diagnostic only; they do not authorize a new gate run or a change to coverage.

- **Hypotheses precede measurement, not orientation.** Read check declarations
  when needed to find the entry points. Keep the owner's and agent's
  expectations separate and record them before timing or looking at outcomes.
  Don't prime readers with them, and reconcile both in the report.
  A surprising result is a finding, not something to explain away.
- **Costs and test value need different evidence.** A recorded slow test is a
  timing lead, not a deletion candidate. In the origin pilot, a test with zero
  reported kills failed when its behavior was independently broken. If neither checkout
  has timings, propose keeping records and take at most one permitted normal run.
  With permission to compare checkouts, time each missing side once instead.
- **Cadence is part of the proposal.** Match checks to risk frequency and the
  cost of a late catch. A short check and full soak can guard different things;
  use the project's runner and the smallest way to select them. Any weaker
  coverage is an owner decision after describing the detection lost or delayed.
- **Report, stop, grill, file.** The `tests and ci review` subject makes the report
  findable in history. This skill names the evidence and trade-off that follow a
  pick; the shared filing and planning skills own their respective contracts.
  [Record locations](body/record-locations.md) are hints, not required tools.

- **Say what stays before moving a slow check (2026-12-26).** A slow check moved to release leaves its fault unseen until then, though a small version often catches the same fault. The replacement must be shown to catch a named product fault, because a test can also be made to fail by editing the test itself. Rules about false passes and about tracing one failure were tried and dropped. Reports already found missing checks, wrong commits and masked failures without them; the false-pass rule did not make reports catch edits during a run, and only one of twelve runs with it noticed an old pass surviving a newer failure.

- **Trace the tested artifact and the release path (2026-12-26).** A current checkout can run an old executable, and a tag check need not protect a hotfix. The [paired runs](tests/pressure-old-builds-and-release-proof-results-2026-12-26.md) retained both prompts but not extra install wording or the two cuts. These are source checks before proposing changes; timing permissions and the setup, selection, filing and planning handoffs are unchanged.
- **Recommend every candidate worth doing (2026-12-27, owner).** Owner: the report recommended one finding where every strong one was worth doing, and the owner had answered “all” to such a question on 2026-12-12 and again on 2026-12-27. A single pick stays right only where candidates rule each other out. `all` leaves out anything that removes or reduces a check, because the owner must choose that after reading what stops being caught.

## Provenance

- Work item 379, *The test audit checks for old builds and unenforced release checks*. A planted fault and a release bypass found in source on a browser-extension project prompted the second advisor council on 2026-12-26.

- Work item 362, *The test audit learns from moving slow checks to release*. Lessons from one browser-extension project, judged against other projects by an advisor council on 2026-12-26.

- Work item 335, *The test audit asks why a check is slow and what the run waits for*. On 2026-12-24 the owner accepted two known gaps on a very large gate and one repeated timing.

- Work item 334, *The test audit counts repeats and silent skips* — two findings from a live audit on 2026-12-23 that the prior inventory did not explicitly request.

- [Rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) and work item 227, *Verification sized to the project* — a short orientation may precede the expectations note, but measurement and outcome evidence may not.

- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- A live audit of a browser-extension project, 2026-12-08, and its scoped
  mutation pilot: little supported bulk pruning, material repeated soak time,
  and an independent failure check that contradicted a zero-kill label.
- Work item 134, *Audit a project's checks* —
  owner decisions about research first, simple proposals and sensible cadence.
- [bc-audit-performance](../bc-audit-performance/CONCEPT.md) — staged audit,
  evidence tiers, visual report and owner selection.
- [bc-prompting-agents](../bc-prompting-agents/CONCEPT.md) — rule-plus-why and
  progressive disclosure.

## Tests

[Everyday stand-in, 2026-12-26](tests/pressure-everyday-stand-in-results-2026-12-26.md) ([scenario](tests/pressure-everyday-stand-in.md)): on two local projects, reports that kept a cheap check for the slow fault went from 2 to 6 of 6. Across those and a hosted-CI project, reports that asked for proof with a product fault went from 0 to 9 of 9. No text caught both ways an old pass can cover the wrong code.

[Slow checks, 2026-12-24](tests/pressure-slow-checks-results-2026-12-24.md): both service reports answered all four questions. Both browser extension reports missed fixed waits and the next limiting path. After clarifying the call log, one of two approved comparisons repeated a recorded run. The project had allowed that run and the report named the mistake. The owner accepted all three misses.

- [Repeated checks and passing jobs with skips](tests/repeats-and-skips/results.md): both changed reports identified the cost reversal and skips. Both earlier reports found the skips; one also calculated the workstation total.

- [Orientation replay](tests/scenario.md#project-native-orientation-replay-b-and-c) and [2026-12-10 results](tests/pressure-orientation-results-2026-12-10.md). Terra low used prior expectations with recorded evidence on the origin, and read check declarations before setting expectations and measuring on the away fixture. Both passed with the final wording; neither passed blind.
- [Gate lesson pressure scenario](tests/pressure-gate-failure-paths-and-freshness.md) and [2026-12-09 results](tests/pressure-gate-failure-paths-and-freshness-results-2026-12-09.md). Terra low passed all four lenses with and blind; no incremental effect shown.

[Pressure scenarios](tests/scenario.md) cover six pressures on a JS browser
extension and a Python service without timing records. All twelve held with
the skill; two of twelve held blind. Only the two timing cells were rerun on
the final wording of the expectations clause; the other ten ran on the wording
before that last tune ([results](tests/results-2026-12-08.md)). The no-checks
and after-pick/no-pipeline branches both held with the current skill and
neither held blind ([branch results](tests/results-2026-12-08-branches.md)).

2026-12-27 [closing recommendation](tests/pressure-recommend-all-strong.md): 0 of 3 old, 0 of 3 with the first wording, 3 of 3 with the wording kept; Terra low.

## Deploy targets

Deployed 2026-12-08 with `scripts/deploy-local-skills.py` (the shared skill bus) from the integrating checkout.

## Standalone use

2026-12-25 · Without the filing or planning skill it leaves items unplanned, says so and names an install. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
