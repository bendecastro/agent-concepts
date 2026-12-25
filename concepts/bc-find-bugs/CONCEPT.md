---
test_kind: pressure
test_status: pass # 2026-12-10: Git and sandbox patch paths PASS (tests/pressure-sandbox-reproduction-2026-12-10.md); 2 with-skill runs each confirmed 9/10 planted bugs, no decoy; blind baseline also confirmed 10/10 but kept no report, tiers or worktree; filing step and plan-every-item handoff 2026-11-24 PASS 3/3 on Terra low in round 3 (filed and planned in place, nothing started; baseline did not plan) (bc-draft-to-ready/tests/pressure-plan-every-item-results-2026-11-24.md); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 missing companions: Terra low held on the final text (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-find-bugs

User-invoked bug hunt over a named area (or a small whole repo). It collects candidates with quoted evidence, reproduces the strongest as failing tests on a hunt branch in a separate worktree, and reports two tiers: **Confirmed** (a reproduction watched failing for the stated reason) and **Suspected** (ranked by evidence, each with why it is not confirmed). After the owner answers, confirmed bugs become `Kind: bug` work items linked to their tests.

## Design decisions

- **Reproductions without Git (item 222, rigidity and narrowness audit group D).** A sandbox and an applicable patch preserve the same failing test and untouched owner copy as the Git worktree default. The branch or patch is the reproduction pointer, not a change to the report sections or verification criterion. [Pressure results](tests/pressure-sandbox-reproduction-2026-12-10.md).

- **Drafts and ready folders (owner decision, 2026-12-09).** The fallback files selected bugs in work-drafts and hands them to the planner just as the shared filing module does.
- **Loads `bc-file-findings` (2026-11-28, item 056-file-findings-module).** §5's filing rules moved to that module; §5 keeps what the hunt supplies (Kind, Source, branch, test, failing output, suspected → investigation items, security items) and a one-line fallback.
All from the owner-approved [council bug hunt plan](../../work/3-done/2026-11/019-council-find-bugs.md); numbers below are that plan's decisions.

- **Loads `bc-safe-runs` (2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback for running code.

- **Standalone parent, council chain later (decision 1).** This skill is the single-agent form. A later `bc-council-find-bugs` chain reuses its candidate block (section 2), reproduction step (3), report (4) and filing (5) unchanged and adds only the council steps; keep those sections self-contained so the chain can point at them.
- **Bounded scope (decision 2).** A named area, or the whole repo only when small; `--since <ref>` narrows to changed code.
- **Proof, not confidence (decision 3).** Only a reproduction watched failing for the stated reason confirms a bug; the test asserts the expected behaviour so it turns green when the bug is fixed. This applies `bc-tdd`'s "watch it fail for the right reason" to bug reports.
- **Reproductions on their own branch (decisions 4, 9).** One agent writes them in a separate worktree on `find-bugs/<hunt-name>`, in the project's test framework or, without one, a script that prints the wrong result and exits non-zero. Failing reproductions are kept and committed: the branch's suite is red on purpose, and filed items name the test.
- **Hunted kinds (decision 7).** Five focuses (inputs/edge cases, error paths, state/data lifecycle, concurrency/ordering, contracts between modules); the chain deals the same list to advisors (decision 8). Security seen in passing is reported as `Kind: security` with a pointer to `bc-security-audit`, not audited. Slowness is out of scope (that is `bc-diagnosing-bugs`' performance loop).
- **Limits (decision 11).** 12 reproductions by default, 10 minutes each, `--max-repro N` raises it; the rest stay suspected, "not attempted". The per-advisor candidate cap belongs to the chain.
- **Filing mirrors bc-improve-codebase-architecture (decision 5).** Report first, owner decides, then: confirmed → `Kind: bug`, `Source: find-bugs` work items placed by the project's work-item rules and `work_index.py --check`; picked suspected → investigation items; rejected → dropped item with the reason; the rest → ideas-file lines; numbered items only from the main checkout. Without a work pipeline the skill files nothing and says so, as `bc-improve-codebase-architecture` does without its table.
- **Report lives on the hunt branch.** A Markdown report at the hunt worktree root, committed with the tests, so items and the report travel together. Choice made here (the plan does not say where the report goes): the branch already holds the evidence and outlives the session, and a temp file would not.
- **Filed items are planned (2026-11-24, owner decision).** After the §5 filing is committed, the skill runs `bc-draft-to-ready` from a settled source on each draft it filed, passing the owner's filing answer and the report, a one-line bug included. `bc-council-find-bugs` inherits this through §5. Sequential handoff, not a nested call (reasoning in `bc-draft-to-ready`'s CONCEPT.md).

## Provenance

- [Council bug hunt plan](../../work/3-done/2026-11/019-council-find-bugs.md) — owner decisions 1–11 and build order.
- [bc-improve-codebase-architecture](../bc-improve-codebase-architecture/body/SKILL.md) — report-then-owner-decides flow, filing roles, `Kind:`/`Source:` lines, main-checkout numbering, no-pipeline fallback.
- [bc-diagnosing-bugs](../bc-diagnosing-bugs/body/SKILL.md) — reproduction-first stance; owns diagnosing and fixing a bug once filed.
- [bc-security-audit](../bc-security-audit/body/SKILL.md) — hand-off target for security findings.
- [bc-tdd](../bc-tdd/body/SKILL.md) — a reproduction must be watched failing for the stated reason.
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — instruction phrasing (rule plus why).
- [bc-setup-project](../bc-setup-project/CONCEPT.md) — `Kind:` placement by `work_index.py --check`.
- Owner decision 2026-11-24: every filed item gets the `bc-draft-to-ready` treatment before it starts (filing-time handoff, pickup rule and `Planned:` provenance).

## Tests

[`tests/scenario.md`](tests/scenario.md) runs the skill on [`tests/practice-project/`](tests/practice-project/) (ten planted bugs, two per focus, plus decoys; key in [`tests/answer-key.md`](tests/answer-key.md), never copied into a run). [Results 2026-11-24](tests/results-2026-11-24.md): both with-skill runs pass; the filing step (owner's answer, work items) was not exercised. Since 2026-11-24 an `all` filing is followed by `bc-draft-to-ready` on each filed item, so a filing check written before that date (and the 2026-11-24 results) describes the earlier expectation. Invoke the skill by slash command in tests: `disable-model-invocation` hides it from the model's list.

## Deploy targets

Not deployed. When deployed: the shared skill bus via `scripts/deploy-local-skills.py`.

## Standalone use

2026-12-25 · Without the filing or planning skill it leaves items unplanned, says so and names an install. With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
