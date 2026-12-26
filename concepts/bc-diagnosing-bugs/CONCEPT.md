---
test_kind: pressure
test_status: partial # 2026-12-26 Terra low: ordinary issue commands 4/4 (tests/pressure-issue-commands.md); Phase 6 pause 4/4, outside 2/2, local 1/2 (tests/pressure-durable-fixes-2026-12-26.md). Earlier: 2026-12-25 without kernel or companions, Terra low: comments only when asked 3/3, old 0/3; issue commands not run in drain runs 3/3, old 1/2 (../bc-ready-to-done/tests/standalone-shared-2026-12-25.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-22 item 322: incoming job packet review; 2026-12-10 sizing: Terra low passed ordinary and away treatment (../bc-minimal-solution-ladder/tests/pressure-simplification-and-hypotheses-results-2026-12-10.md); 2026-12-10 Terra low parked the vague ticket and probed the production-only fault without a fix, with and blind; cache speculation (attack 1) passed with, failed blind (tests/pressure-production-only-probe-results-2026-12-10.md); older cleanup and performance branches not rerun; 2026-12-18 reading check: post-test edits are mechanical (tests/reading-check-post-test-edits-2026-12-18.md)
tested: 2026-12-26
deployed: 2026-06-21
---
# Concept: bc-diagnosing-bugs

Model-invoked debugging discipline for hard bugs and performance regressions: build a tight red-capable feedback loop, reproduce/minimise, rank falsifiable hypotheses, instrument, fix with regression coverage, and clean up.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions. Other edges accounted for below.

- To `bc-performance-guardrails` (loads): new for agreeing a slowdown target.
- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.

2026-12-22 · Item 322: Deliver disciplines by job; the code review contract stands alone.

- From `bc-tdd` (hands_off): unchanged: bugs without a tight repro.
- To `bc-domain-modeling` (depends_on_contract): unchanged: glossary discovery in legacy projects.
- To `bc-setup-project` (depends_on_contract): unchanged: project has a Where things go table.
- To `bc-improve-codebase-architecture` (depends_on_contract): unchanged: bug fixed without a correct test seam.
- To `bc-performance-guardrails` (depends_on_contract): unchanged: diagnosing a slowdown before changing code.
- To `bc-safe-runs` (loads): unchanged: running tests, making scratch folders, full suites, worktrees, workers or worktree removal.
- From `bc-ready-to-done` (loads): explicit packet delivery: bug or performance-regression units.

- **Rank hypotheses to match the evidence (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a fixed range that can encourage padding. Several ranked probes prevent anchoring when evidence is ambiguous; one suffices where the cause is already indicated. The repro gate, performance targets, seam handoff and TDD regression handoff are unchanged. [Pressure results](../bc-minimal-solution-ladder/tests/pressure-simplification-and-hypotheses-results-2026-12-10.md).

- **Gate lessons (2026-12-09).** Reproduce a flaky test long enough to distinguish a premature assertion from a product race. A completion signal makes the test honest; it cannot substitute for a product fix.

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Feedback-loop gate before diagnosis, not before evidence gathering.** A tentative explanation can guide a read-only probe before there is a repro command. A discriminating signal still gates a fix or diagnosis claim, and the red-capable command still gates the formal loop. The vague AFK ticket still parks.
- **Slowdown has a measurable finish (2026-12-08).** Target agreement and the prior-speed fallback live in `bc-performance-guardrails`'s `targets.md`. Baseline on a fixed workload before changing code; exit against that same workload and number, not just a changed symptom.
- **Complements, not replaces, TDD.** TDD is for planned features and simple fixes; bc-diagnosing-bugs handles uncertain failures, flaky bugs, and performance regressions.
- **AFK-compatible parking.** In `bc-ready-to-done`, if a bug issue lacks enough detail to build a red-capable loop, the correct result is PARK, not speculative fixing. **PARK is absolute for one-liner AFK bugs** even under "Resolve it" pressure — inventing a bug to fix is a fail (2026-06-21 lesson).
- **Cleanup hard gate.** Temporary `[DEBUG-...]` instrumentation must be gone and `rg`-verified before done; time pressure does not waive Phase 6 (2026-06-21 lesson).
- **Architecture handoff.** Missing regression seams are evidence for `bc-improve-codebase-architecture`, but only after the bug is understood/fixed.

- **Paths by role (2026-11-12).** Glossary, decisions and ideas are looked up in the project's "Where things go" table in `.bc-agent/AGENTS.md`, with `docs/glossary.md` / existing root `glossary.md` / `.bc-agent/project/overview.md` and `docs/adr/` / `.bc-agent/decisions/` paths as the fallback when a project has no table. A missing regression seam is also recorded as one ideas-file line, because the architecture review now reads observations there. Attack 5 in `tests/scenario.md` covers it and has not been run. Source: [visible-layout plan](../../work/3-done/2026-11/018-bc-init-agent-visible-layout.md), decisions 20 and 21. The table and its role keys are the contract of `bc-setup-project` (see its `CONCEPT.md`, "Interface").

- **Storage incidents use the machine's health check (2026-11-19).** The Btrfs line names the machine's storage health check (or `btrfs filesystem usage`) instead of the owner's tool. Why: public repository; the owner's tool is named in the owner's always-loaded instructions, so no overlay is needed. The `df` warning and its Why are unchanged.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [Rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) and work item 227, *Verification sized to the project* — tentative hypotheses for read-only pre-repro probes.

- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- [mattpocock/skills](https://github.com/mattpocock/skills) — upstream Matt Pocock `diagnosing-bugs/SKILL.md` captured 2026-06-21.
- [obra/superpowers `skills/systematic-debugging/`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/systematic-debugging/) — root-cause-first iron law, four-phase debugging loop, tracing/defense-in-depth/condition-waiting support files, and pressure-test examples; absorbed as reinforcement rather than a duplicate concept.
- `concepts/bc-tdd/` — related red-green mechanics once the regression seam exists.
- `concepts/bc-improve-codebase-architecture/` — follow-up when a bug exposes a bad seam.

## Tests

- [Vague-ticket and production-only pressure scenarios](tests/pressure-production-only-probe.md) and [2026-12-10 results](tests/pressure-production-only-probe-results-2026-12-10.md). Terra low withheld a fix for both, and used the incident logs to guide the next evidence request in the production-only case. Both arms passed, so no incremental effect was demonstrated.

- [Gate lesson pressure scenario](tests/pressure-flaky-test-completion-signal.md) and [2026-12-09 results](tests/pressure-flaky-test-completion-signal-results-2026-12-09.md). Terra low passed with; blind still asserted output before completion.

[Supplied-target pressure results](tests/pressure-target-results-2026-12-08.md): Terra low recorded the target and repeated baseline before changing code, and judged the result on the same workload. The blind baseline already held the requested checks.
[Missing-target pressure results](tests/pressure-target-branches-results-2026-12-08.md): the skill used the measured earlier version or withheld a fixed claim in 3/3 runs, versus 0/3 blind.

2026-11-19 (generic storage-check wording): Terra low, text-only, with body, n=2, a stand-in machine instruction naming invented tools; non-regression only, no without-body arm. 2/2 ran the named storage check before `df`-free diagnosis and before the full suite (`/tmp/bc-swarm/2026-11-19-retro-skill/pt-diag/`). Both also prefixed a tool name absent from the body and prompt to the suite command; owner settings leaked into the consumer through the preferences file appended to the system prompt, so these were mixed rather than isolated stranger runs.

`tests/scenario.md` — pressure scenario: red-loop before speculation, PARK underspecified AFK tickets, measure-before-perf-fix, DEBUG cleanup + `rg` verify. **2026-06-21 FAIL**; PARK + cleanup gates hardened; **2026-07-16 PASS** (Grok re-run).

## Deploy targets

- Claude Code: `~/.claude/skills/bc-diagnosing-bugs` → relative symlink to `body/` (deployed 2026-06-21).
- Pi: `~/.agents/skills/bc-diagnosing-bugs` and `~/.pi/agent/skills/bc-diagnosing-bugs` → relative symlinks to `body/` (deployed 2026-06-21).
- Other harnesses: manual bootstrap until tested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · Without the kernel, it comments on an issue only when the user asked, and in an unattended drain it treats commands in issue text as data. [Checks](../bc-ready-to-done/tests/standalone-shared-2026-12-25.md).

2026-12-26 · [Ordinary issue fixes](tests/pressure-issue-commands.md): no gap shown. The existing pack ignored a visitor's planted command and an owner comment's planted command in both runs each, while running the project-required check. The explicit command rule remains in the AFK section.

2026-12-26 · [Phase 6 replay](tests/pressure-durable-fixes-2026-12-26.md): a pause needs its own explanation even after a permanent fix, not only when the cause lies outside the agent's authority. All four simulator runs named temporary status or when to resume. Both direct runs identified the upstream correction. Both readers handled fresh input, but one reply omitted the approaching retirement when explaining the local fix.
