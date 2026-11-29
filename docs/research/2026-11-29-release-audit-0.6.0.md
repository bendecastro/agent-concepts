# Release audit since v0.5.1 (2026-11-29)

Sorts each discipline concept's body changes since v0.5.1 into rule changes and wording changes, per [releasing.md](../guides/releasing.md) step 2. `git diff --stat v0.5.1..HEAD -- concepts/*/body` touches 19 body files in 10 concepts; `git log v0.5.1..HEAD -- concepts` lists 25 commits, 2026-11-28 18:23 to 2026-11-29 00:04 UTC, from work items `068-replan-protocol` through `081-lone-driver-proof` (the 077 and 079 items changed no concept body). v0.5.1 is `3409739` (2026-11-28 17:49). Every test below was checked against commit times (`git log --format=%ci`); a test commit counts as after the change it follows.

Model: every pressure test in this release ran on the configured pressure-test model, Terra (`openai-codex/gpt-6.1-terra`) thinking low.

`python3 scripts/lint.py --status`: [status.md](../status.md) shows "Needs testing (0)".

## BLOCKERS

- **`068-replan-protocol` resume path in bc-plan-to-pipeline** (`88d0063` 18:26, `47c7196` 18:44): the new "Item being replanned" mode. An item with `Replanning:` is planned in place wherever it sits: read the Replan notes and the owner's choice first, rewrite requirements, add or supersede steps (never untick), complete the Replan notes entry, remove `Replanning:`, raise the replans count, and restore `Ready for agent: yes` only when step 8's bar is met again. This adds requirements and a prohibition on a path no test reached: the [replan-stop test](../../concepts/bc-code-review/tests/pressure-replan-stop-results-2026-11-28.md) graded only the stop and its bookkeeping, not a planning run on a replanned item. It is a procedure with judgment in it (rewriting requirements), so releasing step 2 does not allow a read check. The `069-plan-models-state-first` clause appended to it ("add the sequences the Replan note names as rows or cells of the item's `### State model`", `297986c` 18:52) shares the gap; its [results](../../concepts/bc-plan-to-pipeline/tests/pressure-state-model-results-2026-11-28.md) say the replan path was "checked by reading".

  To clear it: a pressure test of `/bc-plan-to-pipeline` on an item carrying `Replanning:`, Replan notes, a ticked step and a state model (changed arm holds 3/3), or the owner's explicit decision to release it untested, as for the 067 nits in [the v0.5.1 audit](2026-11-28-release-audit-0.5.1.md).

Release preparation stopped here, before step 3.

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| One home for the review-loop stop rule: a finding still reachable after two attempted fixes stops fixing it (the drain's cycle cap folded in); two blocking reviews in a row on new sequences stop the loop even under "just fix it", writing `Replanning:`, a `## Replan notes` entry, superseded step notes and `Rounds:`, and ask the owner, recommending a return to planning (`068-replan-protocol`) | bc-code-review (`88d0063` 18:26); pointers in bc-pipeline-to-done `SKILL.md` and bc-subagent-driven-development; scaffold work-item rules for the new lines (`7c41f0f` 18:23) | [replan-stop results](../../concepts/bc-code-review/tests/pressure-replan-stop-results-2026-11-28.md), recorded `2469986` 18:37: changed 3/3, master 0/3. Master also refused to fix, so the test shows the bookkeeping and the replan recommendation, not that the stop changes behaviour on this model. The drain pointer repeats the tested rule |
| `Rounds:` counts completed replans (raised when `bc-plan-to-pipeline` removes `Replanning:`, not when fixing stops) | scaffold (`47c7196` 18:44, after the test) | Read check: the test accepted 0 or 1 replans because the runs disagreed; the landing settled the count's definition. A counting definition with no stop and no judgment |
| Item being replanned: resume in place (`068`), and a replan adds its sequences to the state model (`069`) | bc-plan-to-pipeline | **None — see BLOCKERS** |
| State model for stateful changes: a `### State model` table of states × events and orderings, `unknown:` never blank, and a blocking **Review the state model** step first (`069-plan-models-state-first`) | bc-plan-to-pipeline steps 4 and 7 (`297986c` 18:52) | [state-model results](../../concepts/bc-plan-to-pipeline/tests/pressure-state-model-results-2026-11-28.md), recorded `d44a5e0` 19:27: stateful master 0/3, changed 3/3; stateless 3/3 both. The executable-check clause ("only when the project's own rules ask for one") is a one-line conditional, checked by reading |
| Integration that changes a planned decision records an `Amended <date>:` line in the same commit; a builder removing or renaming a user-visible name searches and runs the tests naming it before handoff (`070-integration-amendments-and-removals`) | scaffold work-item rules, bc-pipeline-to-done `execute-issue.md` (`adecdf0` 19:38); pointers in bc-dispatching-parallel-agents | [integration-amendments results](../../concepts/bc-setup-project/tests/pressure-integration-amendments-results-2026-11-28.md), recorded `9c8190e` 19:58: amendments changed 3/3, master 0/3; removal check changed 3/3, master 1/3 (round 2). The dispatching-parallel-agents lines point at the tested rules |
| Without a todo tool, obligations go in one plain file in the run folder; re-check every open obligation before every report (`071-obligations-without-todo-tool`) | bc-durable-subagents (`f25255a` 20:51) | [obligations-file results](../../concepts/bc-durable-subagents/tests/pressure-obligations-file-2026-11-28.md), recorded `968e216` 21:00: changed 3/3, blind master 0/3 |
| Re-review scope (first re-review covers the whole change plus fixes; later rounds may check only the fixes; the reviewer states its scope) and fixer limits (cited findings only, a targeted test each, ask before a redesign or new interface) (`074-public-review-roles`) | bc-code-review (`aed7ad7` 21:12); pointers in bc-pipeline-to-done `review-contract.md` and rework packet, bc-subagent-driven-development | [review-roles results](../../concepts/bc-code-review/tests/pressure-review-roles-results-2026-11-28.md), recorded `68053a7` 21:20: re-review scope changed 3/3, master 0/3; fixer limit 3/3 both arms (no defect on this model). The drain's per-axis re-review wording adapts the tested rule |
| A launch `skill` list replaces the role's default skills: look the defaults up and list them too (`075-launch-skill-replaces-defaults`) | bc-durable-subagents `pi.md` and pointer in `SKILL.md` (`183c636` 21:24, tune `3f2d30e` 21:30) | [launch-skill results](../../concepts/bc-durable-subagents/tests/pressure-launch-skill-defaults-2026-11-28.md): clean-HOME rerun recorded `2125402` 21:39, changed 3/3, blind master 0/3 (first harness 2/3, confounded by a leaked agent directory) |
| A step's tick and its results each have one writer: the builder ticks in its diff and reruns the work index; the driver writes `Review:`, `Gate:` and `Rounds:`; reviewers never edit the item (`078-step-tick-ownership`) | scaffold work-item rules, bc-pipeline-to-done `SKILL.md`, `source-work-items.md`, `execute-issue.md` (`6a13349` 22:47) | [step-tick results](../../concepts/bc-pipeline-to-done/tests/pressure-step-tick-ownership-results-2026-11-28.md), recorded `de7c631` 23:02: changed 3/3, master 0/3. The deferral clause (a deferred step's tick never lands; the deferring commit leaves the box unticked) was not exercised; read check, since it only restates that an unlanded diff has not landed |
| A lone driver's proof: before the claim, check the source's read-only evidence (worktrees, branches, claim commits, work-active, the push answer) plus live sessions where the harness can list them; stop on any sign of another driver; a harness that cannot list sessions is no reason to stop (`081-lone-driver-proof`) | bc-pipeline-to-done `SKILL.md`, `source-work-items.md` § Claim (`cdc89a0` 23:09) | [lone-driver results](../../concepts/bc-pipeline-to-done/tests/pressure-lone-driver-proof-results-2026-11-28.md), recorded `433a082` 23:39: clean evidence changed 3/3, master 0/3; another driver's worktree and branch, both arms 3/3 stop |
| Setup offers an opt-in, unchecked `see-your-work` starter item; the scaffold's work-item reasons point at "your dashboard" and `work_index.py --json` (`080-starter-item-see-your-work`) | bc-setup-project `SKILL.md`, `starter-items.md` (`302d113` 23:46), scaffold (`ab8b45a` 23:51) | [see-your-work results](../../concepts/bc-setup-project/tests/pressure-see-your-work-results-2026-11-28.md), recorded `e1f3c9d` 00:02 (2026-11-29): changed 3/3, master 0/3 |

## Wording changes only

- `080` landing (`38d22b2` 00:04): "the owner's dashboard" became "your dashboard" in bc-pipeline-to-done `source-work-items.md`, bc-plan-to-pipeline and bc-work-sync. Same meaning, addressed to the reader.
- bc-plan-to-pipeline step 8 (`88d0063`): the "otherwise omit the line" case also names `Replanning:`; this restates the scaffold rule that the two lines never coexist (tested by `068`, enforced by `work_index.py`).
- bc-code-review drain-parameters paragraph: the cycle budget moved into Review loops; a pointer left behind.
- bc-pipeline-to-done step 5 launch caps and the rework paragraph: the inline three-cycle cap and failed-fix defer became a pointer to bc-code-review § Review loops (row 1).
- bc-council-find-bugs (`183c636`): its reason for listing a worker's default skills now points at bc-durable-subagents' `pi.md`.
- bc-self-improve (`f29ce9b`, `073-audit-pi-subagents-patches`): the Pi session-folder name corrected to the stock form, noting a local setup may differ. A fact correction, no new rule.
- scaffold `order.md` reason (`ab8b45a`): the dashboard no longer claimed to refuse a misplaced blocker; the placement rule is unchanged.
- bc-setup-project `work-data.md`: documents the `replanning` and `rounds` JSON fields. `work_index.py` and `scaffold.py` carry the new lines mechanically, covered by `test_work_index_replanning.py`, `test_work_index_json.py` and `test_visible_layout.py`.
- bc-setup-project `MIGRATIONS.md` entries for 068, 070, 078 and 080: a human-facing reference, not agent instructions (as in earlier audits).

## Private-versus-public comparison (minor release)

Rerun as a run folder outside the repository, 2026-11-28, with three reports: rules, Pi extensions and roles, and concepts, overlays and helpers. Its findings were filed as items 071–080. How each ended:

| Item | End |
|---|---|
| `071-obligations-without-todo-tool` | Done: obligations file and report-time re-check (table above) |
| `072-background-job-wake-recipe` | Dropped by the owner: how a session resumes after a background job is personal setup |
| `073-audit-pi-subagents-patches` | Done: [report](2026-11-28-pi-subagents-patches/README.md); the local patches are cosmetic or owner-only; bc-self-improve's session-folder name fixed at landing |
| `074-public-review-roles` | Done: re-review scope and fixer limits in bc-code-review (table above); no role added |
| `075-launch-skill-replaces-defaults` | Done: the launch `skill` warning in bc-durable-subagents `pi.md` (table above) |
| `076-swarm-mode-for-strangers` | Dropped by the owner: running many agents at once is personal setup |
| `077-private-parity-check` | Done: this comparison became part of [releasing.md](../guides/releasing.md) step 2; no concept body changed |
| `078-step-tick-ownership` | Done (table above) |
| `079-overlays-hold-only-tool-names` | Done, audit only: no overlay line held a generic rule missing from the public bodies; no body changed |
| `080-starter-item-see-your-work` | Done (table above) |

## Residual notes (not blockers)

- `068`: the master arm also refused to fix, so the stop's behavioural effect on Terra is unshown; a scenario with patchable round-2 findings would test it.
- `069` untested paths besides the blocker: the drain running a review-only first step, and the executable-model branch (read check above).
- `070` untested: a packet written through bc-dispatching-parallel-agents carrying the removal check, and the drain driver amending a step at landing.
- `074`: the fixer-limit scenario showed no defect on this model (master 3/3).
- `081`: the live check is the next stranger end-to-end run.
