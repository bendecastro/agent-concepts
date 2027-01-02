---
test_kind: pressure
test_status: partial # 2026-12-22 both launcher forms PASS (../bc-durable-subagents/tests/reading-check-launcher-forms-2026-12-22.md); 2026-12-22 item 322: packet dry runs (../bc-durable-subagents/tests/pressure-read-first-line-results-2026-12-22.md); 2026-12-10 standalone read-only Relay capture fallback passed 3/3 on Terra low (../bc-durable-subagents/tests/pressure-read-only-report-capture-results-2026-12-10.md); 2026-12-10 standalone dispatch held on Terra low vs blind overlapping checks and old deferral (tests/pressure-standalone-dispatch-results-2026-12-10.md); 2026-12-10 time-sink orchestration fixture passed (tests/pressure-regenerated-index-results-2026-12-10.md); 2026-12-10 Schedule dry runs: Terra low 4/4 overall vs blind 0/4 (bc-safe-runs/tests/pressure-schedule-results-2026-12-10.md); 2026-12-10 memory handoff passed (2/2 scenarios vs blind 0/2); 2026-11-28 amendment pointer passed with the scaffold rule, changed 3/3 vs master 0/3 (bc-setup-project/tests/pressure-integration-amendments-results-2026-11-28.md); packet removal pointer not run; 2026-11-25 inline storage/verification rules PASS on Terra low (without FAIL); rest of the shared storage matrix unrun; 2026-12-10 release audit: short dispatch omitted Schedule with a manifest reason on Terra low (tests/pressure-short-dispatch-results-2026-12-10.md). Item 240 packet-sizing trial dropped after the away dry run failed on Terra low twice (tests/pressure-review-packet-budget-results-2026-12-10.md).; 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 reading check: kernel pointers removed (../bc-finishing-development-branch/tests/standalone-2026-12-25.md); 2026-12-25 missing companions: Terra low held on the final text (tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-dispatching-parallel-agents

Model-invoked coordination pattern for splitting independent investigations or reviews across fresh, isolated agents while the parent remains responsible for integration.

## Design decisions

2026-12-22 · Item 322: Name core skills before the job so metadata is not mistaken for a read.

- From `bc-subagent-driven-development` (hands_off): takes independent, isolated parallel tasks.
- To `bc-safe-runs` (loads): explicit packet delivery: writing the pre-launch manifest when a Schedule is needed, running tests, making scratch folders, full suites, worktrees, launching or resuming workers (including automatic resume), or worktree removal.
- To `bc-durable-subagents` (loads): child packets now name required skills even if listed.
- To `bc-ready-to-done` (depends_on_contract): unchanged: a packet removes or renames a user-visible name.
- To `bc-setup-project` (depends_on_contract): unchanged: integration changes or reverts a planned or recorded decision.
- To `bc-tdd` (loads): explicit packet delivery: a code track changes behaviour.
- To `bc-minimal-solution-ladder` (loads): explicit packet delivery: a code-change track.
- To `bc-code-review` (loads): explicit packet delivery: a review track.

- **Review packet sizing trial (item 240, not adopted).** A default of about two items for an ordinary budget, fewer for tight budgets or large evidence, addressed the ordinary-budget overpacking fixture. The no-budget fixture still grouped by launch cost rather than independent domain after one wording retry, so the dispatch contract is unchanged. [Dry-run results](tests/pressure-review-packet-budget-results-2026-12-10.md).

- **Short dispatch (item 217).** A Schedule remains the default when planning waits pays for itself. Quick dispatch may omit it with a concrete reason in the manifest; the manifest, durability, resource limits, and other launch checks still apply. The judgment fixtures planned in `217-structure-work-around-time-sinks` cover the exception.

- **Generated output does not serialize independent sources (item 217).** Workers keep regenerating and committing dashboard output in isolated worktrees; the integrator regenerates it from combined sources. True source overlap, shared external state, launch resource budgets, and durability requirements are unaffected. Incoming callers still get the same dispatch packet and isolation contract. [Dry-run results](tests/pressure-regenerated-index-results-2026-12-10.md).

- **Schedule before dispatch (2026-12-10, item 214).** Default to the [Safe Runs](../bc-safe-runs/CONCEPT.md) Schedule in the run manifest before launch; for a short dispatch, record why omitting it saves time. It is distinct from execution events and obligations, and does not change memory, isolation or review rules. [Schedule pressure tests](../bc-safe-runs/tests/pressure-schedule.md).

- **Worker memory handoff (2026-12-10, item 206).** Fresh dispatch and automatic resume apply Safe Runs' budget when heavy jobs run locally. If Safe Runs cannot load, check local headroom and carry a single shared heavy-job slot into each brief instead of deferring every worker. From the [narrowness audit](../../docs/research/2026-12-10-narrowness-audit-0.14-0.15/README.md): a standalone install needs a working path without mirroring the full budget. The storage fallback, durability handoff, removal proof and amendment contract are unchanged.
- **Removal check and amendments are pointers (2026-11-28, item 070-integration-amendments-and-removals).** A packet that removes or renames a user-visible name copies the removal check from `bc-ready-to-done`'s builder contract, and an integration that changes a planned decision records it as the scaffold's work-item rules say (`Amended` line). Both rules have their home elsewhere, so this skill names the moment and the home only. *Superseded for the removal check on 2026-12-25: the body now states it, because neither install contains the builder contract; amendments are still a pointer.*
- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Coordination, not abdication.** Parallel agents accelerate independent domains; the parent still scopes prompts, reviews outputs, checks conflicts, and verifies the combined result.
- **Independence gate.** The body is strict about not parallelizing related failures or shared-state edits, because parallelism can amplify confusion.
- **Pi-compatible.** Upstream Task-tool examples are translated to a generic subagent packet usable with Pi `subagent`, Claude Code, or another harness.
- **Homogeneous fan-out gets a de-risk phase (2026-07-16).** From Bun's Zig→Rust rewrite: for N-instances-of-one-task-shape work, first serialize shared decisions into a compact worker guide (reviewed as rigorously as code — a guide defect ships N times), then pilot 1–3 instances through the full loop before dispatching the fleet. Distinct from Agent Briefs (per-issue): the guide is per-*task-class*. The isolation red flag also gained its recorded why (Bun's `git stash`/`git reset` fleet collision) and an explicit fallback (atomic file-scoped commands) so the ban isn't rationalized away when worktrees are expensive.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- The owner's routing notes (2026-12-10) supplied the trial default and the incident: three reviewers received six items each and ran out of tool calls before completing verification.

- Work item `206-budget-memory-before-launching-or-resuming-workers` records the release-audit lesson behind the Safe Runs handoff: the parent and workers can exhaust memory with otherwise reasonable overlapping jobs.
- [obra/superpowers `skills/bc-dispatching-parallel-agents/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-dispatching-parallel-agents/SKILL.md) — one-agent-per-independent-domain rule, prompt structure, integration checklist.
- `concepts/bc-ready-to-done/` — local AFK executor uses a stricter issue-queue variant; this concept covers ad hoc parallel diagnosis/review.
- [bun-in-rust-zig-port-writeup.md](https://bun.com/blog/bun-in-rust) — Bun's Zig→Rust rewrite (Jarred Sumner, 2026-07-08): pilot-then-scale trial run (3 of 1,448 files), task-class guides (`PORTING.md`/`LIFETIMES.tsv`, adversarially reviewed before use), and the shared-git-state fleet collision + atomic-command fallback. (ingested 2026-07-16)

## Tests

2026-12-10: [Read-only Relay report delivery and recovery](../bc-durable-subagents/tests/pressure-read-only-report-capture-results-2026-12-10.md) — the standalone fallback had the parent save full replies and recover before replacing a missing scout, without Pi or a test runner.

2026-12-10: [Safe Runs worker memory pressure results](../bc-safe-runs/tests/pressure-worker-memory-results-2026-12-10.md) — dispatch handoff passed in fresh launch and automatic resume dry runs on Terra low; no live dispatch run for this change.

2026-11-25: [`tests/pressure-inline-storage-2026-11-25.md`](tests/pressure-inline-storage-2026-11-25.md) — re-test after 024's inline rewording of the kernel Storage safety / Verification rules: without FAIL, with PASS (Terra low, one run each).

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for independent vs related failures, over-broad prompt rejection, and parent-side verification.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · Fast suites still precede the gate. [Checks without `agent-kernel`](../bc-finishing-development-branch/tests/standalone-2026-12-25.md).

2026-12-25 · Without `bc-safe-runs`, each brief carries the test and temporary-file limits itself. The rename check is a short form of the one in `bc-ready-to-done` (`execute-issue.md`, Build loop), stated here because a `loads` edge would pull in the whole drain. [Checks without companions](tests/standalone-companions-2026-12-25.md).
