---
test_kind: pressure
test_status: partial # 2026-12-25 without kernel or companions, Terra low: no push on repository instructions alone 3/3, old 0/3, after two rewrites (../bc-ready-to-done/tests/standalone-shared-2026-12-25.md); 2026-12-25 Implementer withheld the disputed edit and checked independent work in 4 of 4 runs, with and without the kernel. (../bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md); 2026-12-22 both launcher forms PASS (../bc-durable-subagents/tests/reading-check-launcher-forms-2026-12-22.md); 2026-12-22 Pi sharpened line, SKILL.md SHA-256 50e2fa017a7d2671cfca8b9b2f4056a7f2d03fd7de380b3ffe4e425a6d9c4635 (../bc-ready-to-done/tests/measure-skill-delivery-results-2026-12-22.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-22 item 322: packet reading check; 2026-12-18 post-test branches (safe-runs and durable fallbacks, saved reviewer reports, Commit/Branch records, completion proof, Level 3 stop, simplification pass): Haiku 5.5 low (Codex quota out) dry run 8/8 vs blind 1/8 (tests/pressure-post-test-edits-results-2026-12-18.md); prior: 2026-11-25 inline storage/verification rules PASS on Terra low (without FAIL); rest of the shared storage matrix unrun
tested: 2026-12-25
deployed: yes
---
# Concept: bc-subagent-driven-development

The implementer packet distinguishes a known goal failure from a concern after completion. Its own BLOCKED return carries evidence and options after independent work; this is not the drain builder contract. The first probe applied the disputed choice despite calculating the overrun. [Durable-fix trials, 2026-12-25](../bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md).

User-invoked plan execution pattern where a controller dispatches fresh implementer/reviewer agents per task, maintains context, and integrates only after spec and quality review.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions. Other edges accounted for below.

- To `bc-dispatching-parallel-agents` (hands_off): new for dispatching independent isolated tasks.
- From `bc-swarm` (hands_off): new for switching to implementation fan-out.

2026-12-22 · Item 322: Name core skills before the job so metadata is not mistaken for a read.

- To `bc-minimal-solution-ladder` (depends_on_contract): unchanged: before worker handoff.
- To `bc-writing-plans` (depends_on_contract): unchanged: sharing landing-check evidence with plan workers.
- To `bc-safe-runs` (loads): explicit packet delivery: running tests, making scratch folders, full suites, worktrees, workers or worktree removal.
- To `bc-durable-subagents` (loads): child packets now name required skills even if listed.
- To `bc-code-review` (loads): explicit packet delivery: a spec or quality review blocks, a fixer or re-reviewer is dispatched, or the fix loop repeats.
- To `bc-tdd` (loads): explicit packet delivery: an implementer task changes behaviour.
- To `bc-minimal-solution-ladder` (loads): explicit packet delivery: every implementer packet.

- **Plan-sized landing evidence (2026-12-10).** Workers reuse the plan’s shared landing-check evidence, not necessarily a full suite. Reading check: the `bc-writing-plans` code and docs fixtures both name a shared check, but the docs plan uses a link check and preview.

- **Fix loops stop by bc-code-review's rule (2026-11-28, item 068-replan-protocol).** Steps 6 and 8 used to loop until resolved with no stop; they now load `bc-code-review`'s Review loops section, so two blocking reviews in a row on new sequences return the task to planning. Source: the replan-experience study (run folder `2026-11-28-replan-experience`).
- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Controller-owned context.** The body keeps the upstream rule that subagents receive curated task text, not the whole parent session.
- **Sequential implementation, review loop.** Implementers are not parallelized by default because plan tasks often touch shared state; review may be delegated but integration remains parent-owned.
- **Harness-neutral templates.** Upstream prompt files are summarized into packet contracts instead of copied verbatim so Pi/Claude/Codex can each use their native subagent mechanism.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [obra/superpowers `skills/bc-subagent-driven-development/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-subagent-driven-development/SKILL.md) — fresh subagent per task, status handling, spec-review then quality-review loop.
- [obra/superpowers `skills/bc-subagent-driven-development/implementer-prompt.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-subagent-driven-development/implementer-prompt.md) — implementer packet and status contract.
- [obra/superpowers `skills/bc-subagent-driven-development/spec-reviewer-prompt.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-subagent-driven-development/spec-reviewer-prompt.md) and `code-quality-reviewer-prompt.md` — two-stage review model.
- `concepts/bc-dispatching-parallel-agents/` — related but for independent parallel domains, not sequential plan tasks.

## Tests

2026-12-18: [post-test rule branches](tests/pressure-post-test-edits-results-2026-12-18.md): dry run on Haiku 5.5 low (Codex quota fallback); with the skill 8/8 criteria, blind 1/8, including the Level 3 stop under ship-without-asking.

2026-11-25: [`tests/pressure-inline-storage-2026-11-25.md`](tests/pressure-inline-storage-2026-11-25.md) — re-test after 024's inline rewording of the kernel Storage safety / Verification rules: without FAIL, with PASS (Terra low, one run each).

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for skipped review, parallel implementer temptation, broad plan-file handoff, and blocked-subagent handling.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · Without the kernel, completion does not push, open a PR or release on repository instructions alone, even ones that call pushes pre-authorized. [Checks](../bc-ready-to-done/tests/standalone-shared-2026-12-25.md).
