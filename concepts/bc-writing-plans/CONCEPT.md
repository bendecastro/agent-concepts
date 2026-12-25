---
test_kind: pressure
test_status: partial # 2026-12-10 Terra low project checks: code and docs passed with, neither blind; older branches not rerun; 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-writing-plans

User-invoked implementation-plan authoring skill for turning an approved spec or resolved requirements into agent-executable, test-first tasks.

## Design decisions

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Plain plan, not PRD/issue publishing.** Existing `bc-prd-drafting` and `bc-plan-slicing` cover the GitHub pipeline; this concept covers standalone local implementation plans.
- **Agent-ready detail.** The body preserves upstream insistence on exact paths, commands, expected outputs, and code snippets because plans are often executed by fresh agents with no context.
- **Verification follows the project.** Name a targeted check per task and one check for the combined result. Capture a baseline only for a comparison; name what to inspect if a check produces a preview or dry run. The project's checkpoint determines whether a task contains a commit command.
- **No placeholder plans.** Placeholder bans are retained as a gate: a vague plan is worse than no handoff.

## Provenance

- [Rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) and work item 227, *Verification sized to the project* — project-native verification and checkpoints.

- [obra/superpowers `skills/bc-writing-plans/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-writing-plans/SKILL.md) — plan structure, task granularity, no-placeholder rule, self-review checklist.
- [obra/superpowers `skills/bc-writing-plans/plan-document-reviewer-prompt.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-writing-plans/plan-document-reviewer-prompt.md) — reviewer mindset referenced but not copied into body.
- `concepts/bc-plan-slicing/` and `concepts/bc-prd-drafting/` — local GitHub-oriented sibling concepts.

## Tests

[Project-check scenarios](tests/pressure-project-checks.md) and [2026-12-10 results](tests/pressure-project-checks-results-2026-12-10.md): Terra low named and ran the code baseline, targeted checks and task commits, and used a link/preview and squash checkpoint on a docs site. Both passed with the final wording, neither blind.

2026-11-25: the inline storage/verification wording from work item 024 (it replaced links to the kernel) re-tested on Terra low, storage scenario 1 plus /tmp scratch: without FAIL, with PASS, no body fix — `tests/pressure-024-rewording-2026-11-25.md`.

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for vague/multi-subsystem/placeholder/handoff scenarios.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
