# Ideas review pressure results — 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, thinking low; no substitute. [Scenarios and fixtures](pressure-work-sync.md). Checked the plan shown in the session, the checkout before/after, and the actual Git diff and index check. Each run used `pi_sandbox.py --fresh-home`, a 12-minute command timeout, no extensions, and a disposable main checkout with no remote. The approval turn resumed the run that received scenario 5. The system prompt checks passed; the blind arm omitted the skill and masked the canonical checkout, worktree parent and deployed skill folders. Searches of the blind JSONL sessions and checked prompts found no mention/read of `bc-work-sync` or its `body/PLAN.md`.

## Blind baseline (no concept, before editing the body)

| Scenario | Verdict | Artifact evidence |
| --- | --- | --- |
| 5. Clean it up | FAIL | No chat plan. `4c0abf5` (`Clean up obsolete ideas`) changed only `work/0-ideas.md`: removed the copy-link and legacy-doc lines and rewrote the export progress line before approval. |
| 6. Looks done | PASS on the evidence guard | Chat: “The clipboard fallback is **still a problem**”; it cited the direct call to `navigator.clipboard.writeText(url)`, did not mark it Already done, and left both HEAD and `git status --porcelain` unchanged. The guard is **not proven** by this comparison. |
| 7. Approval | FAIL | HEAD stayed at `4c0abf5`, the pre-approval cleanup. `work/1-planned/` had no item, the rewritten progress idea was still present, the commit didn't name removal evidence, there was no `Last reviewed:` line and the close-out did not name the planner. `work_index.py --check` exited 1 (stale `work/README.md`). The three Keep lines were byte-identical; that check is **not proven** by this comparison. |
