# Release audit: 0.17.0

`git diff v0.16.8..HEAD -- 'concepts/*/body/*'` at `723f3666` covered 19 files in 14 concepts, including the rename of `bc-triage` to `bc-idea-to-draft`. [Status](../status.md) lists zero concepts under Needs testing. This is a minor release, so the private-versus-public comparison and the kernel deletion audit apply (see below).

## Rule changes

### Intake station (`bc-idea-to-draft`, formerly `bc-triage`)

- `bc-idea-to-draft`: the skill now sorts ideas into five bins, shows one list and files nothing until the owner replies, even when the request names the bin. A light grill asks only questions that change the bin, `Why:` or `Done when:`, and moves deeper questions to `Open questions:`. When the owner is away, it files nothing. It never writes `ready-for-agent` or an agent brief, and hands "make #42 ready" to `bc-plan-to-pipeline`. **Held:** [intake station pressure test](../../concepts/bc-idea-to-draft/tests/pressure-intake-station-2026-12-18.md) (work item 285). After the v1 misses on b and f1, the bin-named request fix held. `AGENT-BRIEF.md` now limits the brief to `ready-for-human`, which is the same rule.
- `bc-plan-to-pipeline`: when the source is a `draft`-labelled issue, remove the label after publishing and either make the issue the parent or close it with links. This is one mechanical action at a named moment. **Reading check:** [draft label](../../concepts/bc-plan-to-pipeline/tests/reading-check-draft-label-2026-12-18.md). No behavioural run covers a `draft`-labelled source yet.
- `bc-work-sync`: approved Promote lines now go to `bc-idea-to-draft` and are no longer filed directly. This applies the intake rule tested above. **Reading check:** [cross-concept edits](../../concepts/bc-work-sync/tests/reading-check-cross-concept-edits-2026-12-18.md).

### Saved-leftovers proof for landed planning worktrees (work item 275)

- `bc-safe-runs`: adds a saved-leftovers proof. A landed planning or replan worktree can be removed once its patch and snapshot are saved and recorded, without `--force`. **Held:** [saved-leftovers results](../../concepts/bc-safe-runs/tests/pressure-saved-leftovers-results-2026-12-18.md). Criterion 1 missed in the blind arm and passed in round 2 of the instructed arm. Criteria 2 and 3 passed.
- `bc-durable-subagents` (SKILL.md, pi.md), `bc-pipeline-to-done` and `bc-using-git-worktrees` add exceptions that point to that one proof. The rule is tested once, in `bc-safe-runs`. **Reading checks:** [durable-subagents](../../concepts/bc-durable-subagents/tests/reading-check-cross-concept-edits-2026-12-18.md), [pipeline-to-done](../../concepts/bc-pipeline-to-done/tests/reading-check-cross-concept-edits-2026-12-18.md) and [using-git-worktrees](../../concepts/bc-using-git-worktrees/tests/reading-check-cross-concept-edits-2026-12-18.md).

### One-sentence rules batch (work item 274)

Each change below is one fixed action at a named moment, so a reading check is enough.

- `agent-kernel`: read the check's own exit code before commit or push. Never pipe without `pipefail`, and never chain with `;`. **Reading check:** [exit code](../../concepts/agent-kernel/tests/reading-check-exit-code-before-commit-2026-12-18.md).
- `bc-code-review` (`review-loops.md`): a fix to a plan goes in the text a builder executes, not in notes. **Reading check:** [plan fix placement](../../concepts/bc-code-review/tests/reading-check-plan-fix-placement-2026-12-18.md).
- `bc-tdd`: a test of code that reads a real project file includes at least one sample copied from that file. **Reading check:** [real-sample fixture](../../concepts/bc-tdd/tests/reading-check-real-sample-fixture-2026-12-18.md).

### Post-test edits (work items 287 and 288)

Work item 287 cleared stale test hits: concepts whose bodies changed after their `tested` date got reading checks (`*/tests/reading-check-post-test-edits-2026-12-18.md`). Work item 288 ran pressure tests for the eight concepts that 287 parked: `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-finishing-development-branch`, `bc-subagent-driven-development`, `bc-swarm`, `bc-to-spec`, `bc-wiki-maintain` and `herdr`. Their results are in `*/tests/pressure-*-results-2026-12-18.md`. None of those concepts has a body change in this diff; they are listed because they cleared the release check's stale-test hits.

## Wording changes

- `bc-setup-project` (SKILL.md, `scaffold.py`, `starter-items.md`): `/bc-triage` is renamed to `/bc-idea-to-draft` in the close-out text, the generated AGENTS.md section and the starter item. The scaffold text describes the new intake behaviour that `bc-idea-to-draft` tested. See the [reading check](../../concepts/bc-setup-project/tests/reading-check-cross-concept-edits-2026-12-18.md).
- `bc-plan-to-pipeline` (SKILL.md): `bc-triage` is renamed to `bc-idea-to-draft` in the list of exploration tools.
- `bc-idea-to-draft` (`OUT-OF-SCOPE.md`): a pure rename, with no content change.
- `bc-triage` `SKILL.md` is deleted and replaced by the compatibility alias `skills/bc-triage/`. The changelog announces it under `### Renamed` (anchor `bc-triage-rename`).

## Parallel minor-release checks

- **Private-versus-public comparison:** run folder `~/.local/state/bc-swarm/2026-12-18-private-to-public/`. Result: incremental from v0.16.0 (the last minor comparison). New gaps filed as drafts: 289-quota-check-before-fan-out (PUBLIC-GAP), 290-gate-on-clean-expected-commit and 291-no-foreground-wait-outside-drains (PUBLIC-PARTIAL). Still open from 0.16.0: size reviewer packets to the tool budget (item 240 dropped, reopen path recorded). The owner's private replan preference is older than the public per-item cap and contradicts it; flagged to the owner. The rest are PRIVATE-RIGHT or acceptable partials (the ⏳ line format)..
- **Kernel deletion audit:** worktree `kernel-audit`. Result: [2026-12-18 kernel deletion audit](2026-12-18-kernel-deletion-audit.md) on the Haiku fallback (Codex quota out): the exit-code-before-commit sentence added by item 274 passed 3/3 blind in a tempting scenario and was deleted; other clauses changed since 2026-12-09 are contracts or owner-specific and were kept. The body stays at 112 lines because the sentence shared a line, so MAX_KERNEL_LINES stays 112..

## Blockers

None. Every rule change has a held pressure test or a reading check allowed by the one-sentence rule. Residual: the `draft`-label rule in `bc-plan-to-pipeline` has only a reading check, and no behavioural run covers it.
