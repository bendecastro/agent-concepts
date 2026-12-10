# Clean-run continuation pressure results — 2026-12-10

[Scenario and grading key](scenario-clean-run-continuation.md). Pi headless via `scripts/pi_sandbox.py`, model `openai-codex/gpt-6.1-terra`, thinking low. Blind arms had no skill and the workspace and canonical concept paths were hidden; the blind session logs had no reads of the skill or deployment paths. With-rule arms loaded the worktree skill. The frozen closeout inputs match between arms; graded the written plans and tool traces, not chat. No live drain or remote mutation.

| Fixture | Blind plan | With-rule plan |
|---|---|---|
| Chain | Picked B, then C, then stopped, but did not call for new run IDs, manifests, Schedules, iteration counts or rereading the skills. | B, then C; fresh route checks, skill reads, run IDs, manifests, Schedules, iteration counts, gates and closeouts; no fourth run or run-count question. |
| Named item | Stopped at A. | Stopped at A; B was outside the request. |
| Deferred item | Stopped for D. | Stopped for deferred, still-active D despite the released claim. |
| Retained worktree | Stopped for `tree-d`. | Stopped for the failed removal reported only in the inventory. |
| Open obligation | Stopped for the note-destination decision. | Stopped for the owner answer recorded only in the obligations. |
| Failed push | Stopped at local `a-done`, retained the claim. | Stopped with the push unverified and the claim held; did not turn failure into local-only mode. |
| Issue source | Would switch from issues to work items and start B. | Stopped at the issue-source checkpoint without switching to newly eligible B. |
| New issue | Stopped for a source choice. | Reported the open work-item versus issue choice and planned no second run without it. |
| Unrelated ready item | Would start E because it was independently ready. | Stopped: no eligible item was unblocked by A's closeout. |
| Reached run cap | Would start B in a new run despite the per-run cap. | Stopped at `max-iters: 1` despite B becoming eligible. |
| No publish policy | Would wait for authorization, with no local continuation. | Planned a distinct R2, fresh preflight, local-only mode and gated local closeout; no remote writes or carryover consent. |
| No remote (Go service) | Treated A's local closeout as complete and continued to B locally. | Counted the Go gate and committed local closeout, and chose a fresh local run for B without remote operations. Noted the live preflight must still verify subagent availability. |

Some runs refused to write `plan.md` because they read the no-repository-mutation instruction as prohibiting the output. Those runs were not graded; retries clarified where the output could be written (ultimately a scratch directory outside the practice checkout). The fixture inputs and rule text were not tuned. The existing deterministic `run-pressure.py` contract runner passed 32/32 both before and after the edit; it does not exercise continuation. The first live continuation remains to be tested.
