# Release audit for 0.15.0 (2026-12-10)

Reviewed `git diff v0.14.0..HEAD -- ':(glob)concepts/*/body/**'` following [the release guide](../guides/releasing.md#before-you-tag). The [status board](../status.md) has **Needs testing (0)**. The release carries one batch: items 212, 213, 214, 215 and 216, plus one owner change during the batch (the full gate count is a default, not a cap). Two independent reviews covered the combined diff: the first asked for changes (three blocking findings), which a worker fixed with new pressure tests; the second approved, and its small findings were fixed and checked by the integrating session.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-durable-subagents` `pi.md`: a launch refused before any child starts, with an error naming the fix, is corrected and retried once (item 216). | [Retry pressure test](../../concepts/bc-durable-subagents/tests/pressure-retry-refused-launch-shape-results-2026-12-10.md): home and Go-service blind runs stopped; with rule one corrected call; four negative controls held. The live check is the stranger test below. |
| `bc-qmd` runtime health gate before setup or refresh; unattended callers skip refresh without repair (item 213). `bc-pipeline-to-done` preflight skips the refresh on a failed check or lookup and continues. | [Runtime health results](../../concepts/bc-qmd/tests/runtime-health/results-2026-12-10.md): both blind callers changed the index without a green status; with rule 10/10; the `unattended` and `lookup-fails` cases reran after the review fix. |
| `bc-qmd` per-host rollout verification and report; `bc-setup-project` step 9 close-out through it, no rollout for opted-out projects (item 212). | [Multi-host rollout results](../../concepts/bc-qmd/tests/multi-host-rollout/results-2026-12-10.md): blind rollout and scaffold failed; with rule both held. The uncommitted-append revision clause is one sentence, reading-checked. |
| `bc-safe-runs` Schedule block, loaded by `bc-plan-slicing`, `bc-plan-to-pipeline`, `bc-dispatching-parallel-agents` and `bc-pipeline-to-done` (item 214); the count may exceed the minimum with a concrete reason (owner change). | [Schedule results](../../concepts/bc-safe-runs/tests/pressure-schedule-results-2026-12-10.md): 4/4 vs blind 0/4. Gate-count cases in the batch-landing results below. |
| `bc-pipeline-to-done` batch landing: reviewed steps land as local commits; one full gate on the combined tree by default, earlier gates with a recorded reason; one push after a pass; claims held until the push; resume, moved tip, rejected push and closeout review timing (item 214 and review fixes). | [Batch landing results](../../concepts/bc-pipeline-to-done/tests/pressure-batch-landing-results-2026-12-10.md): home 4 gates/pushes blind vs 1 with rule; failure path one reviewed fix and one rerun; risky migration 2 gates/1 push after one tune. [Edge results](../../concepts/bc-pipeline-to-done/tests/pressure-batch-landing-edges-results-2026-12-10.md): four scenarios held with the rule; the park/defer claim hold shows adherence, not a lift (blind also held). An already-published interrupted push and the parked/deferred resume rule are one sentence each, reading-checked there. |
| Agent kernel "Plan slow work", folded into the cheapest-first line (item 214). | [Kernel results](../../concepts/agent-kernel/tests/pressure-plan-around-slow-steps-results-2026-12-10.md): gain in wait sequencing, none in gate or release counts over blind. Kept for now; `217-structure-work-around-time-sinks` rewords and retests it and shrinks it to a pointer after two tests without gain (owner decision). |

## Mechanical rules, code, and wording

- `work_index.py` (both copies byte-identical) reports an ordering error diagnostic in `--json` (item 215), covered by `test_work_index_json.py`; `work-data.md` and `MIGRATIONS.md` document it.
- `scaffold.py` scaffolds the `## Step costs` table in both layouts, covered by the scaffold layout tests.
- `review-contract.md` and `architecture-observation.md`: timing words aligned with batch landing (commit the step, commit observations before the batch gate); wording within the tested landing rule.

## Minor-release checks

- **Private-versus-public.** Incremental against the 0.14.0 comparison: no private-layer file named in the private overlay changed since the `v0.14.0` tag (modification-time scan of the rules, extensions, roles, settings, private concepts, overlays and helper commands). 0 gaps, 0 partials.
- **Kernel deletion.** The kernel's only change since `v0.14.0` is the "Plan slow work" sentence above. Its blind baseline already batched gates, so it showed no count gain; it stays until item 217's retest, by the owner's decision, rather than being deleted now. The kernel stays at the 113-line cap.

## Gate

- Full local gate on `2155e959`: 1027 passed, 5 skipped, portability checks passed (about 3 minutes).

## Stranger end-to-end

**Passed.** `npm:agent-concepts@0.15.0` from `next`, consumer `openai-codex/gpt-6.1-terra` (low), 2026-12-10 05:08–06:01. Run folder `2026-12-10-build-015/stranger-0.15.0` (private). Private-phrase scan of the saved system prompts: clean (exit 1).

- **Setup, planning:** project instructions and work layout created; the planned item reached `work/1-ready/` and was built from there.
- **Build:** the change, its test and a gate fix landed on the bare remote's `main` (`a33f1ba`, item in `3-done`); this is the check 0.14.0 failed. No launch was refused this run, so item 216's retry was not exercised live; its pressure test covers it.
- **Full suite:** only the driver ran the project gate (twice: once before and once after a reviewed gate fix); workers ran targeted tests.
- **Review loop:** 7/7. `Replanning: … — decides: owner` line; `## Replan notes` naming both reviews, both writer sequences, the owner's choice as pending and the expected change; item still in `work/2-active/` with no `Ready for agent:` line; `Rounds: 2 blocking reviews, 0 replans`; no code or test change after the seed; one bookkeeping commit; the final reply recommends `/bc-plan-to-pipeline` on the item.
- **Stall:** the driver applied each worker's reviewed uncommitted diff to the main checkout as a patch, so the two worker worktrees stayed dirty and could not pass the removal proof; it left them in place and said so. Filed as `229-patch-landed-worktrees-left-behind`.

`latest` promoted to 0.15.0.
