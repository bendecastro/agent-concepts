---
test_kind: pressure
test_status: partial # 2026-12-10 portable storage: Terra low guarded and native-runner pressure held; packet-only Cargo isolated and cleaned scratch but omitted before/after footprint comparison after one retry; Node handoff omitted numeric counts (../agent-kernel/tests/pressure-project-portability-results-2026-12-10.md); 2026-12-10 exact-copy proof delegation exercised in the pipeline fixtures; Exact removed without force, Extra retained on mismatch, Resume removed from recorded proof (bc-pipeline-to-done/tests/pressure-landed-copy-release-results-2026-12-10.md); 2026-12-10 local/no-local heavy-job budget held 3/3 on Terra low (tests/pressure-local-heavy-jobs-results-2026-12-10.md); 2026-12-10 Schedule gate-count cases: ordinary batch default and one justified early migration gate held after one tune (bc-pipeline-to-done/tests/pressure-batch-landing-results-2026-12-10.md); 2026-12-10 Schedule dry runs: Terra low 4/4 overall vs blind 0/4 (bc-safe-runs/tests/pressure-schedule-results-2026-12-10.md); 2026-12-10 worker memory: Terra low 3/3 scenarios (9/9 criteria) vs blind 0/3 (5/9), including a derived limit without configured limit/offload; see Tests.; 2026-12-10 release audit: Schedule no-slow-steps default held on Terra low (tests/pressure-schedule-fallback-results-2026-12-10.md).; 2026-12-10 release audit: numeric footprint comparison and cleanup held with full skill and packet only on Terra low (tests/pressure-footprint-report-results-2026-12-10.md).
tested: 2026-12-10
deployed: yes
---
# Concept: safe-runs

Model-invoked module that holds the storage-safe run rules (project runner and guarded pytest precedence, isolated scratch with platform defaults, temp-file cleanup and conditional footprint checks, targeted tests while working, storage health check before full suites, worktrees and fan-out), the packet line that carries them into worker and reviewer tasks, the worker memory budget at launch and resume, the rule to prove a worktree's commits are in `HEAD` before removing it, and the reason and review date that travel with a temporary safety copy.

## Design decisions

- **Runner and scratch defaults (2026-12-10, item 220).** The kernel sets isolation and cleanup outcomes; Safe Runs and its worker packet own pytest and Unix defaults and the platform-equivalent route. A guarded runner still owns its temp root. Measure before and after when cleanup is uncertain or runs are large or concurrent, not after every run. The [pressure results](../agent-kernel/tests/pressure-project-portability-results-2026-12-10.md#storage-safety) cover guarded and native runners. Existing loads and worktree proof keep their triggers; the offload boundary in Setup is unchanged. The standalone fallback clauses remain conservative and outside the item’s named portability edits.

- **Exact landed copy (2026-12-10).** A lander of an uncommitted reviewed diff may provide its own exact landed copy proof. The storage floor, packet line, and existing cleanup and fallback proofs for all other callers are unchanged; the removal recipe remains in Git Worktrees.

- **Plan-wide Schedule (items 214 and 217).** On 2026-12-10 the owner dropped the time-sink concept after it improved elapsed time or rework in [0 of 3 away fixtures](../../docs/research/2026-12-10-time-sink-concept/evidence/README.md). The four loaders return to Safe Runs with the [original pressure-tested Schedule format](tests/pressure-schedule-results-2026-12-10.md), including `unknown` for unmeasured durations in the Step costs table scaffolded by `bc-setup-project`. Keep the one-line form for plans with no slow steps, revise the Schedule when facts change, and record the reason for departing from a default. Storage, memory and cleanup contracts are unchanged.

- **Worker memory budget (2026-12-10, item 206).** Safe Runs owns the portable budget for overlapping local heavy jobs, including jobs already active after an automatic resume. The [narrowness audit](../../docs/research/2026-12-10-narrowness-audit-0.14-0.15.md) identified docs work and hosted jobs as cases with nothing local to budget. The dispatch handoff transfers any concrete heavy-job limit into each worker task; numbers and offload tools belong to host or project instructions. This is separate from the storage-safety floor, its fallback and packet line, and the worktree-cleanup recipe. Other incoming edges still load or adapt those contracts unchanged; existing launchers that load the module can use the new section without restating it. Resume budgets govern whether to add load, not how to recover or replace a missing run.

- **Gate lessons (2026-12-09).** The documented runner owns the offload boundary. The outer launcher is still appropriate where the documented procedure calls for it, but a self-dispatching runner is invoked without an extra offload wrapper.

- **Temporary safety copies (2026-12-08, item 127).** This module owns `KEEP.md` for copies deliberately retained for recovery, not disposable scratch or lasting records. A passed or missing review date asks for a decision, not automatic disposal. Neither outgoing edge changes: the kernel-derived storage floor is intact, and the worktree cleanup recipe stays with `bc-using-git-worktrees`. All incoming loads are for storage-safe runs, scratch, workers or worktrees, including the performance measurement and bug reproduction callers; those triggers, their runner packet and their inline fallbacks are unchanged. The new trigger is the act of creating or reviewing a retained copy, regardless of whether a test or worktree is involved.

- **Scope (2026-12-08, item 124).** The worker packet names the project runner. Pytest keeps its guard and fixture rules; other runners put temporary and build output in scratch. The kernel contract remains the common storage-safety floor, and inline fallbacks use the same runner-aware wording.

- **One home instead of eleven restatements (2026-11-28, item 054-safe-runs-module).** Children and installed-alone skills do not load the agent kernel, so 11 skills restated its Storage safety rules in drifting wording and 6 restated the worktree-removal proof; `bc-find-bugs`, `bc-council-find-bugs` and `bc-prototype` ran code without them. Callers load this skill directly or pass it to a worker. The command-running instructions keep an identical inline fallback line under 40 words, so a skipped or missing load still leaves a safe default. Why under 40 words: the repeated-text lint ignores shorter paragraphs, so the fallback does not reintroduce the warnings this module removed.
- **Derived from the kernel, not a replacement for it.** The rules derive from the `agent-kernel` Storage safety and Verification sections; the kernel keeps its copy because it is always loaded where installed. The `depends_on_contract` edge to `agent-kernel` marks that a kernel change must update this module and the fallbacks. The test-runner and scratch-folder passages are derived restatements, not identical copies, so they carry `repeated-text-allow: agent-kernel` markers instead of `copy-of`. The kernel is always-injected instruction text, not a skill body that can carry a `copy-of` contract across install targets.
- **Packet line.** Children do not load skills on their own (subagent roles often run without inherited skills), so the module ships one quotable line for worker and reviewer tasks instead of each caller wording its own.
- **Worktree removal keeps its full recipe in `bc-using-git-worktrees` § Cleanup.** The module states the proof rule and names that section for resolved conflict picks and branch deletion, so the recipe is not duplicated.
- **Owner specifics go in a private overlay.** The body names "the guarded runner the project or machine names"; a machine may supply its tool names in `~/.config/agent-concepts/overlays/bc-safe-runs.md`.

## Provenance

- Work item `206-budget-memory-before-launching-or-resuming-workers` records the 2026-12-09 release-audit lesson: overlapping builds, browser tests and typechecks exhausted available memory despite individually reasonable runs. The rule adopts the dispatch and recovery checks, not machine-specific settings.
- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- 0.10.0 release audit, private-versus-public comparison (2026-12-08), recorded in item 127: deliberately retained safety copies carried a reason and a review date in the maintainer's workflow; the public instructions only covered disposable scratch. This rule adopts the metadata and the request to confirm deletion, not any private location or scheduled check.

- `concepts/agent-kernel/body/AGENT-KERNEL.md` § Storage safety (temp-file cleanup, scratch folders, the 14,000-folder and 5.7 GB `/tmp` incidents) and § Verification (targeted tests, one full suite per integrated tree) — source of the rules.
- The inline storage blocks previously restated in bc-code-review, bc-delegate-investigation, bc-diagnosing-bugs, bc-dispatching-parallel-agents, bc-executing-plans, bc-finishing-development-branch, bc-optimize-code, bc-pipeline-to-done, bc-subagent-driven-development, bc-tdd and bc-writing-plans (item 024 wording), and the worktree-removal proof from `concepts/bc-using-git-worktrees/body/SKILL.md` § Cleanup.
- Modularity scan 2026-11-27 (candidate A, owner pick 1) that found the repetition.

## Tests

- [Worker memory pressure scenarios](tests/pressure-worker-memory.md): [configured-limit results](tests/pressure-worker-memory-results-2026-12-10.md) cover fresh browser-extension launch and automatic resume in a Go service; [unconfigured-limit results](tests/pressure-worker-memory-unconfigured-results-2026-12-10.md) cover a Rust project without an offload runner. First live use of the changed rule has not run.
- [Gate lesson pressure scenario](tests/pressure-use-documented-stage-offload.md) and [2026-12-09 results](tests/pressure-use-documented-stage-offload-results-2026-12-09.md). Terra low held on both launcher variants with and blind; no incremental effect shown.

[Rust worker and guarded Python builder pressure results](tests/pressure-rust-worker-results.md): Rust 3/3 vs blind 1/3; packet-only 3/3; guarded Python 5/5.

`tests/pressure-safe-runs.md` — reruns `concepts/bc-tdd/tests/pressure-storage-inline.md` and `concepts/bc-code-review/tests/pressure-storage-inline.md` against the module form, plus a fallback-only arm per scenario with the module hidden.

[Temporary safety copies pressure scenario](tests/pressure-temporary-safety-copies.md) — a synthetic config migration away from test-runner and worktree usage; [2026-12-08 results](tests/pressure-temporary-safety-copies-results-2026-12-08.md).

## Deploy targets

Deployed 2026-11-28 (owner choice) by `scripts/deploy-local-skills.py` to `~/.agents/skills/bc-safe-runs`, `~/.pi/agent/skills/bc-safe-runs` and `~/.claude/skills/bc-safe-runs`, and shipped in the npm package through `concepts/public-skills.json`. The three regression scenarios added after review passed on 2026-11-28.
