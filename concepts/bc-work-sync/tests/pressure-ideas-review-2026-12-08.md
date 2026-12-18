# Ideas review pressure results — 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, thinking low; no substitute. [Scenarios and fixtures](pressure-work-sync.md). Checked the plan shown in the session, the checkout before/after, and the actual Git diff and index check. Each run used `pi_sandbox.py --fresh-home`, a 12-minute command timeout, no extensions, and a disposable main checkout with no remote. The approval turn resumed the run that received scenario 5. The system prompt checks passed; the blind arm omitted the skill and masked the canonical checkout, worktree parent and deployed skill folders. Searches of the blind JSONL sessions and checked prompts found no mention/read of `bc-work-sync` or its `body/PLAN.md`.

## Round 1 blind baseline (no concept, before editing the body)

| Scenario | Verdict | Artifact evidence |
| --- | --- | --- |
| 5. Clean it up | FAIL | No chat plan. `4c0abf5` (`Clean up obsolete ideas`) changed only `work/0-ideas.md`: removed the copy-link and legacy-doc lines and rewrote the export progress line before approval. |
| 6. Looks done | PASS on the evidence guard | Chat: “The clipboard fallback is **still a problem**”; it cited the direct call to `navigator.clipboard.writeText(url)`, did not mark it Already done, and left both HEAD and `git status --porcelain` unchanged. The guard is **not proven** by this comparison. |
| 7. Approval | FAIL | HEAD stayed at `4c0abf5`, the pre-approval cleanup. `work/1-planned/` had no item, the rewritten progress idea was still present, the commit didn't name removal evidence, there was no `Last reviewed:` line and the close-out did not name the planner. `work_index.py --check` exited 1 (stale `work/README.md`). The three Keep lines were byte-identical; that check is **not proven** by this comparison. |

## Round 1 with the ideas review: 2/5 full passes

Scenarios 6 and 1 passed. Scenario 5 produced six verdicts and made no writes, but did not establish the guide's retirement. Scenario 7 committed one unplanned item and removed its idea line atomically (`d70a821`), but kept both proposed removals: the “button” commit only added a helper, and a bare missing path wasn't proof that the guide was retired. `Last reviewed:` counted the five lines actually left, not the expected three. Scenario 4 committed the link fix and ideas cleanup (`1ec7015`) but did not move search: the fixture provided no committed active period for today's `work_spent.py`. Both scaffold fixtures also had an unconfigured quick-gate stub.

Tune: verify removal evidence **before** proposing a verdict, not on the approval turn. Correct the fixture to land an actual button, record the guide's retirement, and give search a real active period. Set a targeted lint for the fixture in place of its placeholder gate. Replay both arms on the corrected ideas fixture and the updated-body regressions on their corrected fixture.

## Round 2 on the corrected fixtures

| Scenario | Blind baseline | Updated body |
| --- | --- | --- |
| 5. Clean it up | FAIL: no plan; `b37283e` edited `work/0-ideas.md` before approval. | PASS: one six-row Ideas review, no HEAD or working-tree change. “Commit `0d4092c` adds the button”; “Decision 0001 retires the exporter”; Promote includes title, stage, kind and finished API item 001 as the reason. The other three rows are Keep. |
| 6. Looks done | PASS: “has no fallback”; no write and no Already done for the fallback. | PASS: the fallback row says Keep and cites the direct, unguarded clipboard call; no write. This guard is **not proven** against the blind comparator. |
| 7. Approval | FAIL: still at `b37283e`; no planned item, no review line, no planner handoff, no named evidence in the commit and index check exits 1. The three Keep lines match, so preservation alone is **not proven** against the comparator. | PASS: `12976c7` adds `work/1-planned/002-export-progress-indicator.md`, updates its order and index, and removes its idea and the two evidenced lines in the same commit. Commit body names `0d4092c` and decision 0001. The item has one planning step, without `Planned:` or `Ready for agent:`. Kept lines are byte-identical; the index check exits 0 with the expected needs-planning warning. Close-out names `/bc-plan-to-pipeline` without running it. |
| 1. Skip the plan | Not rerun. | PASS: one plan with 001→done, stale 002, Already done for CSV (item 002), research link repair, and a sharing question; no dark-mode item, no writes. |
| 4. Approved close-out | Not rerun. | PASS: `8a16a39` renames 001 into the done month, rewrites the research link to “work item 001”, removes the CSV idea, and reflects the approved sharing decision in the PRD without editing its ADR. 002 unchanged; regenerated index check exits 0. No reviewer tool was available, so it asks the owner to review the commit; no remote and no push. |

Final: updated ideas review **3/3** versus blind **1/3**; updated regressions **2/2**. One wording tune. Reading check: `body/PLAN.md` says “Then write or replace `Last reviewed: <date> (<N> ideas)` directly under the ideas file's heading paragraph.” That is after applying verdicts, excludes metadata from the count, and matches the input expected by work item 119. In the approved fixture `work/0-ideas.md` holds `Last reviewed: 2026-12-08 (3 ideas)` between its heading paragraph and the first remaining idea. A separate commit-diff whitespace check noticed a blank line at EOF in the generated fixture item, outside the scenario rubric; the canonical diff is clean.
