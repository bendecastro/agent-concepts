---
test_kind: pressure
test_status: partial # 2026-12-18 post-test branches (safe-runs and durable fallbacks, saved reviewer reports, Commit/Branch records, completion proof, Level 3 stop, simplification pass): Haiku 5.5 low (Codex quota out) dry run 8/8 vs blind 1/8 (tests/pressure-post-test-edits-results-2026-12-18.md); prior: 2026-11-25 inline storage/verification rules PASS on Terra low (without FAIL); rest of the shared storage matrix unrun
tested: 2026-12-18
deployed: yes
---
# Concept: bc-subagent-driven-development

User-invoked plan execution pattern where a controller dispatches fresh implementer/reviewer agents per task, maintains context, and integrates only after spec and quality review.

## Design decisions

- **Plan-sized landing evidence (2026-12-10).** Workers reuse the plan’s shared landing-check evidence, not necessarily a full suite. Reading check: the `bc-writing-plans` code and docs fixtures both name a shared check, but the docs plan uses a link check and preview.

- **Fix loops stop by bc-code-review's rule (2026-11-28, item 068-replan-protocol).** Steps 6 and 8 used to loop until resolved with no stop; they now load `bc-code-review`'s Review loops section, so two blocking reviews in a row on new sequences return the task to planning. Source: the replan-experience study (run folder `2026-11-28-replan-experience`).
- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Controller-owned context.** The body keeps the upstream rule that subagents receive curated task text, not the whole parent session.
- **Sequential implementation, review loop.** Implementers are not parallelized by default because plan tasks often touch shared state; review may be delegated but integration remains parent-owned.
- **Harness-neutral templates.** Upstream prompt files are summarized into packet contracts instead of copied verbatim so Pi/Claude/Codex can each use their native subagent mechanism.

## Provenance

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
