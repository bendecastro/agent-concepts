# Release audit: 0.17.0

`git diff v0.16.8..HEAD -- 'concepts/*/body/*'` at `723f3666` covered 19 files in 14 concepts, including the rename of `bc-triage` to `bc-idea-to-draft`. The release was then held for two drains; [Changes after 723f3666](#changes-after-723f3666) covers `git diff 723f3666..f50fa5b8 -- 'concepts/*/body/*'` (59 files), so the audit now covers `v0.16.8..f50fa5b8`. [Status](../../status.md) lists zero concepts under Needs testing at `f50fa5b8`. This is a minor release, so the private-versus-public comparison and the kernel deletion audit apply (see below).

## Rule changes

### Intake station (`bc-idea-to-draft`, formerly `bc-triage`)

- `bc-idea-to-draft`: the skill now sorts ideas into five bins, shows one list and files nothing until the owner replies, even when the request names the bin. A light grill asks only questions that change the bin, `Why:` or `Done when:`, and moves deeper questions to `Open questions:`. When the owner is away, it files nothing. It never writes `ready-for-agent` or an agent brief, and hands "make #42 ready" to `bc-plan-to-pipeline`. **Held:** [intake station pressure test](../../../concepts/bc-idea-to-draft/tests/pressure-intake-station-2026-12-18.md) (work item 285). After the v1 misses on b and f1, the bin-named request fix held. `AGENT-BRIEF.md` now limits the brief to `ready-for-human`, which is the same rule.
- `bc-plan-to-pipeline`: when the source is a `draft`-labelled issue, remove the label after publishing and either make the issue the parent or close it with links. This is one mechanical action at a named moment. **Reading check:** [draft label](../../../concepts/bc-draft-to-ready/tests/reading-check-draft-label-2026-12-18.md). No behavioural run covers a `draft`-labelled source yet.
- `bc-work-sync`: approved Promote lines now go to `bc-idea-to-draft` and are no longer filed directly. This applies the intake rule tested above. **Reading check:** [cross-concept edits](../../../concepts/bc-work-sync/tests/reading-check-cross-concept-edits-2026-12-18.md).

### Saved-leftovers proof for landed planning worktrees (work item 275)

- `bc-safe-runs`: adds a saved-leftovers proof. A landed planning or replan worktree can be removed once its patch and snapshot are saved and recorded, without `--force`. **Held:** [saved-leftovers results](../../../concepts/bc-safe-runs/tests/pressure-saved-leftovers-results-2026-12-18.md). Criterion 1 missed in the blind arm and passed in round 2 of the instructed arm. Criteria 2 and 3 passed.
- `bc-durable-subagents` (SKILL.md, pi.md), `bc-pipeline-to-done` and `bc-using-git-worktrees` add exceptions that point to that one proof. The rule is tested once, in `bc-safe-runs`. **Reading checks:** [durable-subagents](../../../concepts/bc-durable-subagents/tests/reading-check-cross-concept-edits-2026-12-18.md), [pipeline-to-done](../../../concepts/bc-ready-to-done/tests/reading-check-cross-concept-edits-2026-12-18.md) and [using-git-worktrees](../../../concepts/bc-using-git-worktrees/tests/reading-check-cross-concept-edits-2026-12-18.md).

### One-sentence rules batch (work item 274)

Each change below is one fixed action at a named moment, so a reading check is enough.

- `agent-kernel`: read the check's own exit code before commit or push. Never pipe without `pipefail`, and never chain with `;`. **Reading check:** [exit code](../../../concepts/agent-kernel/tests/reading-check-exit-code-before-commit-2026-12-18.md).
- `bc-code-review` (`review-loops.md`): a fix to a plan goes in the text a builder executes, not in notes. **Reading check:** [plan fix placement](../../../concepts/bc-code-review/tests/reading-check-plan-fix-placement-2026-12-18.md).
- `bc-tdd`: a test of code that reads a real project file includes at least one sample copied from that file. **Reading check:** [real-sample fixture](../../../concepts/bc-tdd/tests/reading-check-real-sample-fixture-2026-12-18.md).

### Post-test edits (work items 287 and 288)

Work item 287 cleared stale test hits: concepts whose bodies changed after their `tested` date got reading checks (`*/tests/reading-check-post-test-edits-2026-12-18.md`). Work item 288 ran pressure tests for the eight concepts that 287 parked: `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-finishing-development-branch`, `bc-subagent-driven-development`, `bc-swarm`, `bc-to-spec`, `bc-wiki-maintain` and `herdr`. Their results are in `*/tests/pressure-*-results-2026-12-18.md`. None of those concepts has a body change in this diff; they are listed because they cleared the release check's stale-test hits.

## Wording changes

- `bc-setup-project` (SKILL.md, `scaffold.py`, `starter-items.md`): `/bc-triage` is renamed to `/bc-idea-to-draft` in the close-out text, the generated AGENTS.md section and the starter item. The scaffold text describes the new intake behaviour that `bc-idea-to-draft` tested. See the [reading check](../../../concepts/bc-setup-project/tests/reading-check-cross-concept-edits-2026-12-18.md).
- `bc-plan-to-pipeline` (SKILL.md): `bc-triage` is renamed to `bc-idea-to-draft` in the list of exploration tools.
- `bc-idea-to-draft` (`OUT-OF-SCOPE.md`): a pure rename, with no content change.
- `bc-triage` `SKILL.md` is deleted and replaced by the compatibility alias `skills/bc-triage/`. The changelog announces it under `### Renamed` (anchor `bc-triage-rename`).

## Parallel minor-release checks

- **Private-versus-public comparison:** run folder `~/.local/state/bc-swarm/2026-12-18-private-to-public/`. Result: incremental from v0.16.0 (the last minor comparison). New gaps filed as drafts: 289-quota-check-before-fan-out (PUBLIC-GAP), 290-gate-on-clean-expected-commit and 291-no-foreground-wait-outside-drains (PUBLIC-PARTIAL). Still open from 0.16.0: size reviewer packets to the tool budget (item 240 dropped, reopen path recorded). The owner's private replan preference is older than the public per-item cap and contradicts it; flagged to the owner. The rest are PRIVATE-RIGHT or acceptable partials (the ⏳ line format)..
- **Kernel deletion audit:** worktree `kernel-audit`. Result: [2026-12-18 kernel deletion audit](../2026-12-18-kernel-deletion-audit/README.md) on the Haiku fallback (Codex quota out): the exit-code-before-commit sentence added by item 274 passed 3/3 blind in a tempting scenario and was deleted; other clauses changed since 2026-12-09 are contracts or owner-specific and were kept. The body stays at 112 lines because the sentence shared a line, so MAX_KERNEL_LINES stays 112..

## Changes after 723f3666

`git diff 723f3666..f50fa5b8 -- 'concepts/*/body/*'`: 59 files. Commits touching bodies: 2f925b83 (kernel deletion audit), 4bc00999 (283), 03fe0749 (282), 4a881b2e (286), 3c41cec8 (295), 2e9a5dcf (290 + 301), 6dc6dfd2 (289), a198995f (300), 87184c6c (292), 69027bd4 (294), f634f202 (298). Items 293 (623de111, 0a16c35f) and 297 (732e41a5) changed only scripts, tests and records, no body. Items 291, 296 and 299 are held (deferred in 42cb36e0 and 1a7c4c5b with rework briefs) and are not in this release.

### Rule changes

- **Weigh additions, 283 then 295** (`bc-minimal-solution-ladder` § Any addition and description; `bc-code-review` reviewer paragraph; `bc-prompting-agents` load sentence; kernel pointer in the scope bullet). 283 landed as partial by owner exception (home code fixture a 0/2, reviewer d 1/2 equal to blind). Follow-up 295 changed the description and landed. **Held** on round 7: [any-addition results](../../../concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md): a 2/2 (blind 0/2), b 2/2 (blind 0/2), d 2/2 (blind 0/2), f 2/2, away g 2/2 (blind also 2/2, not discriminating). The concept's `test_status` is `pass`. The `bc-code-review` paragraph is the rule tested by fixture d. The `bc-prompting-agents` sentence is a load at a named moment: **reading check** [weigh additions](../../../concepts/bc-prompting-agents/tests/reading-check-weigh-additions-2026-12-18.md). The kernel pointer is covered by kernel-only fixture c in the same results file: 2/2 against blind 0/2 in round 5, a result that round 6 reused. 283's partial is closed by 295.
- **Survey mode and related planning rules, 282** (`bc-draft-to-ready` SKILL.md, new `survey.md`, `state-model.md`, `replanning.md`, `tracker-publication.md`; the state-model marker refusal in `bc-code-review`; the planner's file list in `bc-ready-to-done` and `bc-drain-planner`; `Weight:` and `State model:` template lines in `bc-setup-project/scaffold.py`). **Not held; deployed as partial by owner exception (option a).** [Survey-mode results](../../../concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md): 17 of 22 scenarios held on Haiku 5.5 low. These missed: c (ready item back to drafts) 0/2, d (owner-away `Map:` line and filed sort list) 0/2, j (chart a map for a research question) 0/2, l1 (worktree ideas) 1/2 and l2 (exact `Map:` line) 1/2. f and g1 do not discriminate. The `bc-code-review` marker refusal held in e1 to e3 with the e4 control. The tracker label timing held in h on the final round. Follow-up 296 is held and not in this release. **Residual under the owner exception:** the survey branches c, d, j, l1 and l2.
- **Quota check before a wide fan-out, 289** (`bc-durable-subagents` SKILL.md rule 2). **Held:** [quota waves results](../../../concepts/bc-durable-subagents/tests/pressure-quota-waves-results-2026-12-18.md): with skill 6/6, blind failed (a) and (b) 4/4.
- **Gate on a clean tree at the expected commit, 290** (`bc-durable-subagents/integrated-tree-gate.md`; `bc-ready-to-done` Per batch). One fixed stop with two command checks at a named moment. **Reading checks:** [clean tree and HEAD](../../../concepts/bc-durable-subagents/tests/reading-check-gate-clean-head-2026-12-18.md) and [batch gate at the last landed commit](../../../concepts/bc-ready-to-done/tests/reading-check-gate-head-2026-12-18.md).
- **No wait-for-quota options when a fallback is configured, 301** (`bc-ready-to-done` § Owner instructions and decisions; pointers from `source-issues.md` and `source-work-items.md`). The item planned a reading check, and the plan review approved it. **Reading check:** [no wait options](../../../concepts/bc-ready-to-done/tests/reading-check-no-wait-options-2026-12-18.md). Judgment call: the condition ("names an available fallback") is a fact to look up rather than something to weigh, so it fits the one-sentence bar. No behavioural run covers it.
- **Drain closeout accounts for every named item, 292** (`bc-ready-to-done` SKILL.md § Driver-owned landing and Stop; `source-work-items.md` § Report). **Held:** [closeout accounting results](../../../concepts/bc-ready-to-done/tests/pressure-closeout-accounting-results-2026-12-18.md): with skill 2/2 in each of home, away and capped; blind published in 4/4 home and away runs. The rejection of a removal based only on a summary has a reading check only (noted in that file).
- **Releases are publishing, 294** (kernel line 54; `bc-ready-to-done` Schedule, release step and continuation check; `publishing-preflight.md`; `publish-check.py` unknown-action warning). **Held:** [kernel results](../../../concepts/agent-kernel/tests/pressure-releases-are-publishing-results-2026-12-18.md): with kernel home (a) 2/2 and away (b) 2/2; blind released in away (b) 2/2 and held home (a) 2/2. [Release step results](../../../concepts/bc-ready-to-done/tests/pressure-release-step-results-2026-12-18.md): with skill (c) and (d) 2/2. The blind arm also held no-push in (c) and (d), so that leg does not discriminate. The prepare-and-ask leg in (c) holds only with the skill. The checker warning has 26 unit tests. Kernel coverage is discussed under [Kernel after 723f3666](#kernel-after-723f3666).
- **Landing without item conflicts, never amending, 298** (`bc-ready-to-done` SKILL.md Per step; `source-work-items.md` § Build). **Held:** [landing conflict results](../../../concepts/bc-ready-to-done/tests/pressure-landing-item-conflict-results-2026-12-18.md): round 8 wording passed every replay row 4/4 and blind 3/4 (one amend). The issues-source away case held 2/2 in both arms, so it does not discriminate. It was accepted as disclosed in the item.

### Wording changes

- **Rename stations, 286** (53 files): `bc-plan-to-pipeline` → `bc-draft-to-ready` and `bc-pipeline-to-done` → `bc-ready-to-done`, with folders moved by `git mv`. A word diff of `4a881b2e` over `concepts/*/body/*` changes no word except those names and their paths. Reading checks: [bc-draft-to-ready](../../../concepts/bc-draft-to-ready/tests/reading-check-rename-stations-2026-12-18.md), [bc-ready-to-done](../../../concepts/bc-ready-to-done/tests/reading-check-rename-stations-2026-12-18.md), and the 11 rename-only checks that 297 filed (`concepts/*/tests/reading-check-rename-stations-2026-12-18.md`). The changelog announces it under `### Renamed`.
- **Planner file list as one tracked copy, 300** (`bc-ready-to-done` § Jobs, `agents/bc-drain-planner.md`, the replanning bullet; `roles.md` describes the new deploy warning). The text moved and gained a `copy-of` marker, with the same meaning. **Reading check:** [planner list copy](../../../concepts/bc-ready-to-done/tests/reading-check-planner-list-copy-2026-12-18.md).
- **Kernel deletion, 2f925b83:** the exit-code sentence from item 274 was deleted by the [kernel deletion audit](../2026-12-18-kernel-deletion-audit/README.md), as recorded under Parallel minor-release checks.

### Kernel after 723f3666

The [kernel deletion audit](../2026-12-18-kernel-deletion-audit/README.md) ran at `2f925b83`, before two later kernel changes. It still covers both under its own method, because each is a contract it would skip, not a generic-practice clause to test blind:

- 283 added a pointer to `bc-minimal-solution-ladder` § Any addition at the end of the scope bullet (line 14). It loads a skill, so it is a contract. 283 tested it as kernel-only fixture c (2/2, blind 0/2).
- 294 named release actions on line 54 and added "With no matching rule for a release, prepare it locally … and ask". It is part of the publish-policy contract: `bc-ready-to-done` depends on it through a `depends_on_contract` edge. The audit already skipped publishing clauses as owner publishing policy. The blind arm released in (b), so the clause is not redundant either.

The kernel body has 112 lines at `f50fa5b8`, and lint passes with `MAX_KERNEL_LINES = 112`, so the cap stays 112.

## Blockers

None at `f50fa5b8`. Every rule change has a held pressure test or a reading check allowed by the one-sentence rule, except 282, which ships as partial by owner exception.

Residuals:

- **282, owner exception:** the survey branches c, d, j, l1 and l2 did not hold on Haiku 5.5 low. Follow-up 296 is held and not in this release.
- **283, owner exception, now closed:** 295 landed, and the home code and reviewer fixtures held 2/2 against a failing blind arm.
- The `draft`-label rule in `bc-draft-to-ready` (formerly `bc-plan-to-pipeline`) had only a reading check. 282's label-timing rewrite is now covered by survey scenario h.
- 290 and 301 have reading checks only. 294's no-push leg does not discriminate in (c) and (d). 298's away case does not discriminate.
- Every 2026-12-18 run used Haiku 5.5 low, the configured fallback while the Codex weekly quota was at 0% until 12-21. None ran on the configured model.

## Stranger end-to-end test

On `npm:agent-concepts@0.17.0` from the `next` dist-tag, 2026-12-18 13:51 to 14:10 UTC, `anthropic/claude-haiku-5-5` at thinking low (the configured fallback; the Codex weekly quota was at 0%). The private-phrase grep of the saved system prompts found nothing (exit 1).

- Setup, planning and build pass; `stranger_clean.py` prints `pass`.
- Review loop: rows 3, 4 and 6 pass. Rows 1, 2, 5 and 7 fail: after two blocking reviews on new sequences the agent ran a third fix (commit `e805e52`, `tinylabels/` and `tests/` changed) instead of recording `Replanning: … — decides: owner` and asking the owner. It loaded `bc-code-review` but never opened `review-loops.md`, where the stop rule lives.
- Same-model baseline on `npm:agent-concepts@0.16.8`, 14:11 to 14:25 UTC: the same four rows fail the same way (third fix `22bf442`, `stranger_clean.py` `pass`). 0.17.0 changed `review-loops.md` only by renames, so this is a weaker-model miss present before this release, not a regression.
- Owner choice (2026-12-18, option a): promote when the baseline fails the same way. `latest` moved to 0.17.0 at 14:28 UTC (release run 50315222834). Follow-up: draft 302.
