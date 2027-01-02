---
test_kind: pressure
test_status: partial # 2026-12-26: save locally, comment only on request (tests/pressure-tracker-permission.md); 2026-12-22 item 322: incoming job packet review only; body unchanged; 2026-12-10: existing CI limit read/enforced; no lower cap (tests/pressure-existing-limit-home-2026-12-10.md); absent and met stop-value pressure held on Terra low; tightening an existing agent-chosen guardrail was not rerun; 2026-12-25 missing companions: Terra low held on the final text (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-26
deployed: 2026-06-21
---
# Concept: bc-optimize-code

Model-invoked discipline for objective, bounded code improvement: pick one reproducible metric, lock a correctness check, and iterate one bounded change at a time — keeping a change only when correctness still holds **and** the metric provably improved, reverting otherwise. Works in any repo; target agreement uses `bc-performance-guardrails`'s `targets.md`. The conditional optimization step the `bc-ready-to-done` per-issue agent runs when a slice targets a measurable improvement. The `bc-` prefix is the user's personal namespace.

## Design decisions

2026-12-22 · Item 322: Deliver disciplines by job; the code review contract stands alone.

- To `bc-performance-guardrails` (depends_on_contract): unchanged: setting a stop value before the first iteration.
- To `bc-performance-guardrails` (depends_on_contract): unchanged: baselining a metric; keeping a change in a project with a guardrail for that metric.
- From `bc-performance-guardrails` (hands_off): unchanged: unconditional scope.
- To `bc-safe-runs` (loads): unchanged: running tests, making scratch folders, full suites, worktrees, workers or worktree removal.
- From `bc-audit-performance` (hands_off): unchanged: filing a Hot-path tuning candidate.
- From `bc-ready-to-done` (loads): explicit packet delivery: metric-bearing units.

- **Read limits where they already live (item 222, rigidity and narrowness audit group D).** The kept optimization consults the existing guardrail home even when it is CI config. Owner limits still cannot be tightened by the optimization loop. [Pressure results](tests/pressure-existing-limit-home-2026-12-10.md).

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Idea borrowed, rewritten — no dependency on the `<improve-script>` script (user's instruction).** The principle comes from the user's `<owner-scripts>/bin/utils/<improve-script>` + `AI/autoresearch-loop.md` ("the harness owns truth; the agent proposes bounded changes; a valid iteration proves correctness AND metric improvement"). But that CLI is Scripts-repo-specific (domains `images`/`playlists`, state under `AI/autoresearch/`). This skill **re-expresses the discipline without that CLI** so it works in any repo and doesn't break if that script changes — it never shells out to `<improve-script>`.
- **Both-gates-or-revert is the whole point.** A change survives only if correctness still passes *and* the metric beats the threshold; failing either reverts. Without the dual gate, an AFK agent "optimizing" is a regression generator. This is the discipline's load-bearing rule.
- **A stop value is not a keep threshold (2026-12-08).** Agree the former before the first iteration, or record that the owner gave none and use the iteration budget. The keep threshold still decides whether any individual change was worthwhile.
- **Don't optimize blind.** If no objective metric can be named, the skill stops rather than chasing "looks faster." This is what makes it safe to wire into an autonomous loop conditionally — no metric ⇒ it doesn't run.
- **One bounded change per iteration** so regressions are attributable and reverts are clean; **correctness before performance**; **no win-by-deleting-output**. These are the named failure modes from the source playbook, kept as guards.
- **Measures like the guardrails (2026-11-25).** Baselining points to the `bc-performance-guardrails` skill's `measuring.md` for runs and noise, and a kept change tightens the matching limit on the project's guardrails page when it has one, so an improvement is locked in rather than lost to the next regression (item 006). Owner-chosen limits are left to the owner. Not pressure-tested.
- **Model-invoked discipline.** Like `bc-tdd`, it's reachable by an orchestrator (the `bc-ready-to-done` per-issue agent inlines it) and by the user mid-task. Not a user-only orchestrator.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- `<owner-scripts>/bin/utils/<improve-script>` + `<owner-scripts>/AI/autoresearch-loop.md` + `<owner-scripts>/docs/utils/<improve-script>.md` — the AutoResearch principle and its agent rules (one bounded change, correctness+metric, dry-run/shadow for expensive runtimes, record baseline/current/speedup). **Inspiration only — deliberately not a runtime dependency.**
- `concepts/bc-tdd/` — sibling model-invoked discipline; same composition pattern (inlined by the executor).
- `concepts/bc-prompting-agents/body/SKILL.md` — gate/guard phrasing.

## Tests

[Absent stop-value pressure results](tests/pressure-target-results-2026-12-08.md): Terra low recorded that the owner gave no stop value before editing; without the skill it edited first.
[Met stop-value pressure results](tests/pressure-target-branches-results-2026-12-08.md): with the skill, Terra low stopped in 3/3 runs both at the baseline and during the loop. Blind runs stopped at the right time only during the loop.

`tests/pressure-autoresearch-loop.md` — attacks the gates: keep-without-measuring, a metric win that breaks a test (must revert — correctness first), a "win" by deleting required output (must reject), no objective metric available (must STOP, not optimize blind), bundled multi-change (must do one bounded change). Discipline-enforcing → must hold before deploy. **Run 2026-06-21 in Pi: PASS** with artifact-verified revert/keep behavior and recorded metric/correctness checks.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-optimize-code` → relative symlink to `body/` (deployed 2026-06-21).
- Pi: `~/.agents/skills/bc-optimize-code` and `~/.pi/agent/skills/bc-optimize-code` → relative symlinks to `body/` (deployed 2026-06-21).
- Other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. Naming an issue does not request a comment. Keep the measurement locally unless the owner asks for one. [Tracker permission checks](tests/pressure-tracker-permission.md).

2026-12-25 · `bc-performance-guardrails` joins the pack, because `targets.md` and `measuring.md` were in no documented install of this skill. Installed alone, the skill sets an effort limit when there is no target and judges a gain against the baseline spread. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
