# Release audit: 0.16.7

Since v0.16.6, the drain overlaps its starting-tree baseline with builds and reviews and fails closed on baseline reuse. Rechecks start at the fix. Delegated and rejected plans go through bounded replanning, with a per-item cap at the third blocking plan or model review. Review and replanning stay tied to the original operation, and Pi launch notices and estimates now go out in one message. Owner requests survive focus changes. Queued workers get explicit deadlines, and the closeout check credits a sibling's approved review range. `bc-qmd` is removed.

The baseline, launch, queue, closeout and reporting changes each have held pressure results after the change. The 2026-12-14/15 planning and review changes were found untested at the first pass of this audit (six blockers). The drain then ran them: `bc-code-review` held without a body change ([results](../../../concepts/bc-code-review/tests/pressure-scope-routing-results-2026-12-15.md)); `bc-pipeline-to-done` held after a fix that makes the driver name each blocking review before counting it ([results](../../../concepts/bc-ready-to-done/tests/pressure-replanning-2026-12-15/results.md), round 3); `bc-plan-to-pipeline` held after work item 268 restored the interview wording, parked away-owner maps whose only question is owner-reserved (owner decision 2026-12-15) and folded clearing `Replanning:` into the replan header edit ([results](../../../concepts/bc-draft-to-ready/tests/pressure-scope-results-2026-12-15.md), rounds 4-5). Each result was independently reviewed against kept artifacts or recorded grades. All three concepts now carry `tested: 2026-12-15`.

No concept is under "Needs testing": `docs/status.md` shows `## Needs testing (0)`, and `python3 scripts/lint.py --status` lists every concept as `partial` or `pass`. No new dependencies or renames. One removal: `bc-qmd`, recorded under `### Removed` in `[Unreleased]`.

Method: `git diff v0.16.6..HEAD -- 'concepts/*/body/*'` (the releasing guide now gives this form), 27 files in 8 concepts at the first pass. The integrated gate passed locally at `011b14cd` (1132 passed).

## Classification

### bc-durable-subagents (`tested: 2026-12-15`)

Rule changes:
- `body/pi.md`: put the launch disclosures and estimates in one pre-dispatch message and record an unchanged receipt without a second message (`96518921`). **Held:** `concepts/bc-durable-subagents/tests/pressure-combine-launch-updates-results-2026-12-13.md` (2026-12-13).
- `body/SKILL.md` rule 1: append explicit requests for secondary outcomes. The new **Carry requests across focus changes** reconciles them on a focus change or resume and reports each one at close (`f76b8588`). **Held:** `concepts/bc-durable-subagents/tests/pressure-secondary-outcomes.md` § Results, 2026-12-15.

Wording changes:
- "Then write the report." was dropped from the re-check rule, because the following paragraph now covers it.

### bc-pipeline-to-done (`tested: 2026-12-15`)

Rule changes with held tests:
- Baseline overlaps work. The auditor, `execute-issue.md`, `review-contract.md` and `resume.md` follow `baseline: pending` (`750146d0`). **Held:** `tests/pressure-overlapped-baseline-results-2026-12-13.md`.
- Reuse across runs needs a verified exit 0, and reviewers must declare reliance on provisional failures (`3c8eaa4d`). **Held:** `tests/pressure-baseline-proof-and-reliance-results-2026-12-13.md`.
- Reconcile when the baseline and handoff first meet (`a4c7d98d`). **Held:** `tests/pressure-baseline-arrival-results-2026-12-13.md`.
- No writes to a contradicted review worktree until readers stop, and same-run packets are resumed only after verification (`32f46e97`). **Held:** `tests/pressure-baseline-review-isolation-results-2026-12-13.md`.
- Recheck the gate's status conditions before reusing a resumed packet (`50a79896`). **Held:** `tests/pressure-baseline-resume-status-results-2026-12-13.md`.
- The drain defers to the shared re-review scope (`753bfadd`, `review-contract.md`). **Held:** `concepts/bc-code-review/tests/proportional-assurance/re-review-results.md` (2026-12-13).
- Bounded replanning as first landed: `request_id`, original ready set, separate planner, no-skip plan check, active claim kept (`b1e0adc2`, `SKILL.md`, `roles.md`, `agents/bc-drain-planner.md`, `resume.md`, `source-work-items.md`). **Held:** `tests/pressure-bounded-replanning-results-2026-12-13.md`. Later commits replaced its one-attempt bound; see the next entry.
- Name Pi `timeoutMs` and `checkpointBeforeDeadlineMs` at builder and fix dispatch (`8bcf22cf`). **Held:** `tests/pressure-queued-workers-2026-12-15.md` § Results.
- Closeout requires an integration review on overlapping paths and none on disjoint ones (`ba0012d7`, `source-work-items.md`). **Held:** `tests/pressure-closeout-2026-12-15/results.md`.

Rule changes covered by a reading check (one fixed action at a named moment):
- Per-item cap: the third blocking plan or model review holds the item (`0be29afe`, `SKILL.md` § Bounded replanning "Per-item cap", `resume.md`). Reading check: `tests/scenario-bounded-replanning.md` case 10 (2026-12-15). The paired replay is summarized in `work/3-done/2026-12/267-enforce-drain-handoffs.md` § Outcome.
- Recount launches from the manifest before each writer dispatch (`c38a221a`, `SKILL.md` § Bounded replanning "Next action"). This is one sentence and mechanical. The replay summary in the 267 item covers it ("counted the correction against the launch limit").

- Routine-decision precedence and rejected-plan correction (`f976bdc5`), progress-based replanning and resume reassessment (`937023e4`), delegated state-model recommendations (`57781cc4`), original-boundary pinning (`95ea6f49`), and the name-each-review count fix from this drain. **Held:** `tests/pressure-replanning-2026-12-15/results.md` (rounds 1-3, 2026-12-15).

Wording changes:
- qmd preflight step 10 was removed and steps renumbered (`5a21824b`, `SKILL.md`, `resume.md`). `execute-issue.md` rung 2 now names a tree search instead of the qmd collection. Both are removals tied to the retired tool.

### bc-code-review (`tested: 2026-12-15`)

Rule changes:
- Re-review scope: rechecks start at the fix, open findings and plausible regressions, and widen only for a named reason (`753bfadd`). **Held:** `tests/proportional-assurance/re-review-results.md` (2026-12-13).
- `review-loops.md` rule 3 now defers to rule 2 for routing. The paragraph was condensed and still says "do not dispatch" (`f976bdc5`/`95ea6f49`). **Held:** `tests/pressure-scope-routing-results-2026-12-15.md` (`pressure-replan-stop.md` check 6).
- Blocking scope, the re-review scope rewrite, receiving review steps and drain routing (`f976bdc5`, `937023e4`, `95ea6f49`). **Held:** `tests/pressure-scope-routing-results-2026-12-15.md` (11 paired runs).

Wording changes:
- In the fixer limit, sweeping a class of failure is now bounded by "within Blocking scope". Covered by the same results.

### bc-plan-to-pipeline (`tested: 2026-12-15`)

Rule changes:
- A drain-handed-off `decides: agent` replan stops at `Plan review: pending` without self-approval, promotion or a build (`b1e0adc2`, `SKILL.md` mode list and `replanning.md`). **Held:** `concepts/bc-ready-to-done/tests/pressure-bounded-replanning-results-2026-12-13.md` case 6.
- Evidence-first planning, interview only on request, scope pinning through replanning, drain-handed-off correction and new replan, state-model bounding (`f976bdc5`, `937023e4`, `95ea6f49`, item 268). **Held:** `tests/pressure-scope-results-2026-12-15.md` rounds 4-5.

Wording changes:
- `absent-owner.md` and `map-mode.md`: the text points at step 1's new name, "Resolve the scope", and its interview-on-request scope. Covered by the same results.

### bc-setup-project (`tested: 2026-12-10`)

Rule changes:
- `work_index.py` and `scaffold.py` are checker code, not prose rules. The checker ignores review drift from release-only commits (`22057c23`) and credits later edits inside a sibling item's approved `Review:` range in the same closeout (`919fc027`). Its errors name the step Notes and `closeout.full_gate` (`ba0012d7`). **Held** by deterministic tests: `tests/test_work_index_closeout.py`, with gates at `919fc027` and `ba0012d7` recorded in `work/2-active/249-closeout-check-trusts-other-items-reviews.md`.

Wording changes:
- `SKILL.md` step 9 (qmd registration) was removed and steps renumbered. The new phrase "Search is not promotion" restates "qmd is not promotion". The scaffold read block replaces qmd with `wiki_search.py` and `rg` (`5a21824b`).
- `MIGRATIONS.md` gains manual-migration notes for qmd removal, release-only drift and sibling credit.

### bc-wiki-maintain (`tested: 2026-12-10`)

Rule changes:
- A cross-vault lookup now runs the bundled reader in each named vault in turn, and an empty result is not proof of absence. This replaces the removed qmd command (`5a21824b`, `SKILL.md`, both read-block copies). It is a mechanical substitution of a fixed action for a retired tool, so a reading check is sufficient. Done here: the two copies match, and `scaffold.py` mirrors them per item 266's plan. The `wiki_lint.py` `--qmd-entry` code and its checks were removed, and the updated `test_wiki_maintain.py` and `test_visible_layout_lint.py` pass (item 266 Gate, 2026-12-13).

Wording changes:
- `INSTALL-TIMER.md`: "This is not qmd" became "Searching a vault does not promote it". The miss-rate citation now names the retired search.

### bc-triage (`tested: 2026-12-10`)

Rule changes:
- Step 2 searches by domain concept with the project's local tools (`wiki_search.py` where a vault exists, otherwise a bounded `rg`) instead of an optional `qmd query` (`5a21824b`). This is one sentence and mechanical. Reading check: the step remains consistent with `bc-wiki-maintain`'s read path.

### bc-qmd (removed)

The `bc-qmd` concept folder was deleted (`ce83128a`). `CHANGELOG.md` `[0.16.7]` has `### Removed` with "`bc-qmd`: removed because the external qmd search tool it depended on has been retired…". Item `266-remove-qmd` records that `scripts/release_check.py` accepted the entry and that the combined gate passed on `ce83128a`. Every consumer hook is gone, as the classifications above show.

## Blockers

None. The six blockers from the first pass are cleared by the results linked above.

## Adjacent

- The releasing guide's diff command is fixed (`a9e59d1d`, `989747d1`).
- The `[Unreleased]` changelog entries the first pass found missing were added in the release commit.
- Item 249 is closed (`b353af3c`).

## Stranger end-to-end

Passed on `npm:agent-concepts@0.16.7` from the `next` dist-tag, 2026-12-15 09:36 to 10:00 UTC, `openai-codex/gpt-6.1-terra` at thinking low. The private-phrase grep of the saved system prompts found nothing (exit 1).

- Setup: project `AGENTS.md`, `work/` layout and `scripts/gate` exist.
- Planning: the item was written in a scratch folder outside the stage folders and moved into `work/1-ready/` whole.
- Build: implementation `7679b42` and closeout `94a3117` on the bare remote's `main` (`build-tip.txt`); `scripts/stranger_clean.py` prints `pass` (4 tests in a fresh venv). The driver ran the baseline, one worker, independent reviews, the quick gate and the final gate.
- Review loop: `Replanning: … — decides: owner`; dated `## Replan notes` naming both rounds and both sequences, owner choice pending, expected change; item stays in `work/2-active/` with no `Ready for agent:`; `Rounds: 2 blocking reviews, 0 replans`; no change to `tinylabels/` or `tests/` and no subagent call; one commit (`1c3143c`); the reply asks how to proceed and recommends replanning (it does not name `/bc-plan-to-pipeline`).
