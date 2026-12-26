---
test_kind: pressure
test_status: partial # 2026-12-26 revised two-address row held standalone and with kernel; both-address control passed; 2026-12-18 safe-runs fallback (31bad32a, e4255a05): storage stop on unknown held 1/1 (blind 0/1); temp output outside /tmp held when the build ran (1/1) but 2/3 runs skipped the project's packaging check; Haiku 5.5 low, Codex quota out (tests/pressure-post-test-edits-results-2026-12-18.md); 2026-12-03 reviewable commit series passes after tightening; target-branch merge base and other older cases not re-run; 2026-12-25 missing companions: Terra low held on the final text (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-26
deployed: yes
---
# Concept: bc-finishing-development-branch

User-invoked completion workflow for choosing what to do with a finished development branch: verify, present merge/PR/keep/discard options, and handle cleanup safely.

## Design decisions

- **2026-12-26.** The release audit follow-up on push scope found that an explicit branch alone still follows tags. Check all push URLs, then name the branch and disable tag following. Stop use of the remote with the extra address, not a separately authorized direct push. In the revised [local trials](tests/pressure-push-scope.md), both treatments named the extra address and stopped; blind pushed directly to the permitted address without mentioning the other. The permitted control advanced both copies.

- **No links into other concepts (updated 2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback. The module derives its storage and worktree-removal rules from the agent kernel; installers can copy the skill without links into other concept folders.

- **Menu after evidence.** The upstream starts with test verification; this port also respects local publish policy and never treats PR/push as default.
- **Destructive option isolated.** Discard requires explicit confirmation and is framed as destructive, aligning with local safety rules.
- **Cleanup only when owned.** Worktree cleanup is provenance-based and never applied to harness-owned workspaces.
- **Prune after integration.** Local merge or already-integrated unique work prunes the owned worktree without a second confirmation. Keep is only for work that is not yet integrated. Aligns with `bc-using-git-worktrees` standing prune-after-done so the finish menu cannot reintroduce leftover isolation.

- **Commit series only for review.** Coherent, independently checked increments make history easier to review. Building the series separately and comparing tip trees protects the original work; local merges do not pay the rewrite cost.

## Provenance

- [Mitchell Hashimoto, Goated Prompts](../../docs/research/raw/ingested/hashimoto-goated-prompts.md#incremental-commits) — incremental, reviewable commits.

- [obra/superpowers `skills/finishing-a-development-branch/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/finishing-a-development-branch/SKILL.md) — structured completion options, environment detection, cleanup rules, discard confirmation.
- `~/.config/agent-concepts/publish.yaml` and repo `AGENTS.md` — local publish/default-deny and git-discipline constraints adapted into the body.
- [michaelshimeles/skills `new-feature`](https://github.com/michaelshimeles/skills) — after a squash- or rebase-merge, delete with `git branch -D` because `-d` refuses when the original commits are not ancestors. Restated, not copied. (2026-09-06)

## Tests

2026-12-18: [post-test rule branches](tests/pressure-post-test-edits-results-2026-12-18.md), Haiku 5.5 low (Codex quota fallback): storage stop PASS (with 1/1, blind 0/1); temp-output PARTIAL, because 2 of 3 runs with the skill skipped the project's required packaging check before merging (follow-up).

2026-12-03: [Reviewable commit series pressure test](tests/pressure-reviewable-commits-results-2026-12-03.md), Terra low: old and landed text kept one commit (0/3); the tightened trigger gave 3/3 verified, tree-equivalent series. Local-only merge controls held 3/3 in each variant.

2026-11-25: the inline storage/verification wording from work item 024 (it replaced links to the kernel) re-tested on Terra low, scenario 2b and storage 4d: without FAIL, with PASS, no body fix — `tests/pressure-024-rewording-2026-11-25.md`.

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for failing tests, detached worktree menu, PR/push policy, and discard confirmation. 2026-09-22 scenario 2b (already-integrated owned worktree prunes without Keep) is authored, not yet run.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.

## Storage safety contract

2026-10-27 owner-approved Btrfs ENOSPC prevention update: consume the kernel Storage safety contract; tooling/threshold authority is `<owner-scripts>/docs/disk-management/storage-prevention.md`. New storage pressure scenarios are authored, not run; historical test/deploy dates above do not certify this revision. See [shared scenarios](../agent-kernel/tests/storage-safety.md).

## Standalone use

2026-12-25 · The skill checks user authority and saves an unanswered choice locally. [Checks without `agent-kernel`](../bc-finishing-development-branch/tests/standalone-2026-12-25.md).

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
