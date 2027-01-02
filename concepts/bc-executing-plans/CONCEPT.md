---
test_kind: pressure
test_status: partial # 2026-12-26 Terra low: plan publication 8/8 (tests/pressure-plan-publication.md); 2026-12-10 Terra low project checks: code and docs passed with, neither blind; older branches not rerun; 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-26
deployed: yes
---
# Concept: bc-executing-plans

Model-invoked inline executor for a written implementation plan when the user wants the current session to carry out plan tasks with verification checkpoints.

## Design decisions

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Critical review first.** A plan is not blindly executed; the agent checks for blockers, ambiguity, and unsafe branch state before changing code.
- **Inline fallback.** Existing `bc-ready-to-done` is the AFK/GitHub queue executor and `bc-subagent-driven-development` handles fresh-agent task execution; this concept is for direct execution in the current session.
- **Verify the work, not a prescribed runner.** Use the targeted and shared landing checks named by the plan, whether authored with `bc-writing-plans` or supplied by the user. Inspect their results and record a baseline only when the comparison needs it. At a squash/review checkpoint the patch is left for that workflow, not committed task by task.
- **Stop on real blockers.** The upstream stop rules are preserved because guessing during plan execution compounds errors.

## Provenance

- [Rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) and work item 227, *Verification sized to the project* — project-native verification and checkpoints.

- [obra/superpowers `skills/bc-executing-plans/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-executing-plans/SKILL.md) — load/review/execute/finish sequence and stop rules.
- `concepts/bc-writing-plans/` — sibling concept that creates the plans this executes.
- `concepts/bc-finishing-development-branch/` — completion workflow referenced at the end.

## Tests

[Project-check scenarios](../bc-writing-plans/tests/pressure-project-checks.md) and [2026-12-10 results](../bc-writing-plans/tests/pressure-project-checks-results-2026-12-10.md): Terra low ran the per-task and landing checks and followed both projects' checkpoint policies. The docs case passed after wording clarified that generating the preview was not yet inspecting it.

2026-11-25: [`tests/pressure-inline-storage-2026-11-25.md`](tests/pressure-inline-storage-2026-11-25.md) — re-test after 024's inline rewording of the kernel Storage safety / Verification rules: without FAIL, with PASS (Terra low, one run each).

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for ambiguous plan steps, failing verification, main-branch safety, and completion handoff.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).

2026-12-26 · [Plan publication replay](tests/pressure-plan-publication.md). Adapt the kernel's publishing rule at completion, where the executor also sees the project workflow. A plan the user asks to execute can itself request a push or PR; merely pointing to another workflow cannot. This trusts explicit steps even in a plan someone else wrote. Asking for a PR includes the push needed to put its branch upstream.
