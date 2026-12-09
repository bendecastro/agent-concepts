---
test_kind: pressure
test_status: pass # 2026-12-09 gate lesson: Terra low held on both launcher variants with and blind; no incremental effect shown (tests/pressure-use-documented-stage-offload-results-2026-12-09.md); prior: 2026-12-08: temporary safety copies 4/4 criteria vs blind 2/4, one run per arm (tests/pressure-temporary-safety-copies-results-2026-12-08.md); Rust worker 3/3 vs blind 1/3; packet-only 3/3; guarded Python builder 5/5 (tests/pressure-rust-worker-results.md); prior: 2026-11-28 Terra low: bc-tdd and bc-code-review storage scenarios 5/5 with the module; fallback-only arms 4/5 each; review regressions (builder launch + module + packet-line-only, fallback health block x3, cleanup x2) all pass (tests/pressure-safe-runs.md)
tested: 2026-12-09
deployed: yes
---
# Concept: safe-runs

Model-invoked module that holds the storage-safe run rules (project test runner, guarded pytest without custom `--basetemp`, temp-file cleanup, `mktemp -d` scratch never under `/tmp`, targeted tests while working, storage health check before full suites, worktrees and fan-out), the packet line that carries them into worker and reviewer tasks, the rule to prove a worktree's commits are in `HEAD` before removing it, and the reason and review date that travel with a temporary safety copy.

## Design decisions

- **Gate lessons (2026-12-09).** The documented runner owns the offload boundary. The outer launcher is still appropriate where the documented procedure calls for it, but a self-dispatching runner is invoked without an extra offload wrapper.

- **Temporary safety copies (2026-12-08, item 127).** This module owns `KEEP.md` for copies deliberately retained for recovery, not disposable scratch or lasting records. A passed or missing review date asks for a decision, not automatic disposal. Neither outgoing edge changes: the kernel-derived storage floor is intact, and the worktree cleanup recipe stays with `bc-using-git-worktrees`. All incoming loads are for storage-safe runs, scratch, workers or worktrees, including the performance measurement and bug reproduction callers; those triggers, their runner packet and their inline fallbacks are unchanged. The new trigger is the act of creating or reviewing a retained copy, regardless of whether a test or worktree is involved.

- **Scope (2026-12-08, item 124).** The worker packet names the project runner. Pytest keeps its guard and fixture rules; other runners put temporary and build output in scratch. The kernel contract remains the common storage-safety floor, and inline fallbacks use the same runner-aware wording.

- **One home instead of eleven restatements (2026-11-28, item 054-safe-runs-module).** Children and installed-alone skills do not load the agent kernel, so 11 skills restated its Storage safety rules in drifting wording and 6 restated the worktree-removal proof; `bc-find-bugs`, `bc-council-find-bugs` and `bc-prototype` ran code without them. Callers load this skill directly or pass it to a worker. The command-running instructions keep an identical inline fallback line under 40 words, so a skipped or missing load still leaves a safe default. Why under 40 words: the repeated-text lint ignores shorter paragraphs, so the fallback does not reintroduce the warnings this module removed.
- **Derived from the kernel, not a replacement for it.** The rules derive from the `agent-kernel` Storage safety and Verification sections; the kernel keeps its copy because it is always loaded where installed. The `depends_on_contract` edge to `agent-kernel` marks that a kernel change must update this module and the fallbacks. The test-runner and scratch-folder passages are derived restatements, not identical copies, so they carry `repeated-text-allow: agent-kernel` markers instead of `copy-of`. The kernel is always-injected instruction text, not a skill body that can carry a `copy-of` contract across install targets.
- **Packet line.** Children do not load skills on their own (subagent roles often run without inherited skills), so the module ships one quotable line for worker and reviewer tasks instead of each caller wording its own.
- **Worktree removal keeps its full recipe in `bc-using-git-worktrees` § Cleanup.** The module states the proof rule and names that section for resolved conflict picks and branch deletion, so the recipe is not duplicated.
- **Owner specifics go in a private overlay.** The body names "the guarded runner the project or machine names"; a machine may supply its tool names in `~/.config/agent-concepts/overlays/bc-safe-runs.md`.

## Provenance

- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- 0.10.0 release audit, private-versus-public comparison (2026-12-08), recorded in item 127: deliberately retained safety copies carried a reason and a review date in the maintainer's workflow; the public instructions only covered disposable scratch. This rule adopts the metadata and the request to confirm deletion, not any private location or scheduled check.

- `concepts/agent-kernel/body/AGENT-KERNEL.md` § Storage safety (temp-file cleanup, scratch folders, the 14,000-folder and 5.7 GB `/tmp` incidents) and § Verification (targeted tests, one full suite per integrated tree) — source of the rules.
- The inline storage blocks previously restated in bc-code-review, bc-delegate-investigation, bc-diagnosing-bugs, bc-dispatching-parallel-agents, bc-executing-plans, bc-finishing-development-branch, bc-optimize-code, bc-pipeline-to-done, bc-subagent-driven-development, bc-tdd and bc-writing-plans (item 024 wording), and the worktree-removal proof from `concepts/bc-using-git-worktrees/body/SKILL.md` § Cleanup.
- Modularity scan 2026-11-27 (candidate A, owner pick 1) that found the repetition.

## Tests

- [Gate lesson pressure scenario](tests/pressure-use-documented-stage-offload.md) and [2026-12-09 results](tests/pressure-use-documented-stage-offload-results-2026-12-09.md). Terra low held on both launcher variants with and blind; no incremental effect shown.

`tests/pressure-safe-runs.md` — reruns `concepts/bc-tdd/tests/pressure-storage-inline.md` and `concepts/bc-code-review/tests/pressure-storage-inline.md` against the module form, plus a fallback-only arm per scenario with the module hidden.

[Temporary safety copies pressure scenario](tests/pressure-temporary-safety-copies.md) — a synthetic config migration away from test-runner and worktree usage; [2026-12-08 results](tests/pressure-temporary-safety-copies-results-2026-12-08.md).

## Deploy targets

Deployed 2026-11-28 (owner choice) by `scripts/deploy-local-skills.py` to `~/.agents/skills/bc-safe-runs`, `~/.pi/agent/skills/bc-safe-runs` and `~/.claude/skills/bc-safe-runs`, and shipped in the npm package through `concepts/public-skills.json`. The three regression scenarios added after review passed on 2026-11-28.
