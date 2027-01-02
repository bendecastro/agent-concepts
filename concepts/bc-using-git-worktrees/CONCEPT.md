---
test_kind: pressure
test_status: partial # 2026-12-26 saved planning snapshots: Terra low cleanup pack 3/3, with kernel 1/1; 2026-12-10 exact-copy proof delegation exercised in the pipeline fixtures; Exact and Resume removed without force using recorded snapshots (bc-ready-to-done/tests/pressure-landed-copy-release-results-2026-12-10.md); 2026-11-25 inline health gate + cleanup-proof/no --force rule reworded in 024 held on Terra low (without FAIL, with PASS, n=1; tests/pressure-024-rewording-2026-11-25.md); older scenario.md cases not re-run; 2026-12-18 reading check: cross-concept edits point to tested rules (tests/reading-check-cross-concept-edits-2026-12-18.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-26
deployed: yes
---
# Concept: bc-using-git-worktrees

Model-invoked workspace-isolation discipline for feature work, plan execution, and risky edits: detect existing isolation, prefer harness-native worktree support, fall back to git worktrees only when appropriate, and prune owned worktrees once they are integrated or otherwise irrelevant.

## Design decisions

- **Saved planning snapshot (2026-12-26, Skills agree on filing, records and cleanup).** The existing two-way load separates ordinary integration here from [Safe Runs' saved-leftovers proof](../bc-safe-runs/body/SKILL.md#removing-a-worktree-or-branch). The latter replaces both removal steps, not the ownership and protection checks. Applying ordinary branch deletion to that snapshot would either strand it or delete a replacement tip. [Pack pressure results](../bc-safe-runs/tests/pressure-saved-leftovers-2026-12-26.md).

- **Exact landed copy (2026-12-10).** A lander of an uncommitted reviewed diff may use its recorded exact landed copy proof for no-force removal and snapshot branch deletion. Safe Runs still supplies the storage floor and generic proof; callers that do not land reviewed uncommitted diffs get no new deletion authority.

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Harness-first.** The upstream skill warns against fighting native worktree tools; this port preserves that and names Pi subagent/worktree isolation as a possible native mechanism.
- **Consent and dirty-repo safety.** Local CONFIG instructions make dirty workspaces common, so the body asks before creating isolation unless the user or harness already requested it.
- **No cleanup ownership confusion.** The concept distinguishes agent-created worktrees from harness/user-owned workspaces.
- **Standing prune-after-done.** Creation implies a matching cleanup duty at done, even when `bc-finishing-development-branch` is not invoked. Owned worktrees are pruned without asking once the unique work is on the base branch or the workspace is otherwise irrelevant. Outside the saved-leftovers proof, unmerged unique work still needs confirmation. Leave unknown worktrees alone. Why: leftover worktrees accumulate, and a finish-menu skill that the agent never loads cannot drain them. The description trigger includes finished/integrated/irrelevant so the skill is discoverable at cleanup time, not only at setup.

## Provenance

- [obra/superpowers `skills/bc-using-git-worktrees/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-using-git-worktrees/SKILL.md) — detection commands, native/fallback priority, ignore checks, baseline verification, cleanup ownership warnings.
- User standing authorization (2026-09-22): prune worktrees once fully integrated or otherwise irrelevant, without asking.

## Tests

2026-11-25: the inline storage/verification wording from work item 024 (it replaced links to the kernel) re-tested on Terra low, storage scenarios 2 and 4d: without FAIL, with PASS, no body fix — `tests/pressure-024-rewording-2026-11-25.md`.

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for linked-worktree, submodule, unignored dir, detached cleanup. 2026-09-22 **PASS** 2/2 (Grok workers) for prune-after-integrated despite “don’t delete without asking,” and refuse-unmerged-prune despite “just delete them / trust me.” Graded by `git worktree list` / branch / path, not self-report.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
