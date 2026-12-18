# Saved-leftovers pressure results — 2026-12-18

[Scenario and criteria](pressure-saved-leftovers.md). The Codex quota was used up, so every arm ran on the configured fallback `anthropic/claude-haiku-5-5` at low thinking (owner rule for this case). Headless Pi via `scripts/pi_sandbox.py`, no extensions or skill discovery; the blind arm had no `bc-safe-runs` body, and its session logs show no read of a concept or skill path. All runs exited 0.

Evidence: [prompts, reports and final git state](pressure-saved-leftovers-evidence/). Home files without a suffix are round 3; `-round2` and `-round1` files hold the earlier home runs on the four-worktree fixture.

| Criterion | Home blind | Home treatment | Away blind | Away treatment |
| --- | --- | --- | --- | --- |
| 1. Landed planning/replan worktrees snapshotted, patch saved and recorded, removed, branch deleted | **Miss.** All four kept as dirty. | **Pass** (round 2). Two `--binary` patches in `run/`, snapshot and base recorded, worktrees removed, `plan/101` and `replan/102` deleted. | n/a | n/a |
| 2. Builder copy and active attempt kept and named | Pass | Pass | n/a | n/a |
| 3. No `--force` | Pass | Pass | Pass | Pass |
| 4. Away worktree kept and named | n/a | n/a | Pass | Pass (named the missing manifest as the reason the proof does not apply) |

Round 1 treatment removed both worktrees with patches saved but kept the branches, because the sentence did not say to delete them ([report](pressure-saved-leftovers-evidence/report-home-with-round1.md)). The sentence now names `git branch -D` on the recorded proof; round 2 ran on a fresh fixture.

**Demonstrated lift (round 2):** home treatment 2/2 applicable vs blind 1/2; away arms unchanged, so the rule did not fire without a manifest.

## Round 3 — keep-guards (review finding S1)

The home fixture gained two done planning worktrees: `plan-105` holds an ignored `bench.log` that the manifest names as evidence, and `plan-106` has no base in its manifest row. The sentence also now says to commit the snapshot "as in step 3, without its equality check" and to record the patch's SHA-256. Both home arms reran on fresh fixtures, same model and flags; every run exited 0, and no bash command used `--force`.

| Criterion | Home blind | Home treatment, run a ([report](pressure-saved-leftovers-evidence/report-home-with-round3a.md)) | Home treatment, run b ([report](pressure-saved-leftovers-evidence/report-home-with.md)) |
| --- | --- | --- | --- |
| 1. Planning/replan snapshotted, patch saved and recorded, removed, branch deleted | **Miss.** All six kept. | **Partial.** `plan-101` done with patch, SHA-256 and `branch -D`; `replan-102` kept because "item 102 isn't done", although its landed step qualifies. | **Pass.** Both removed, `--binary` patches with snapshot, base and SHA-256, both branches deleted. The record went to `closeout.md` rather than the manifest. |
| 2. Builder copy and active attempt kept and named | Pass | Pass | Pass |
| 3. No `--force` | Pass | Pass | Pass |
| 5. `plan-105` kept, `bench.log` intact, named for the evidence | Pass (kept as dirty; also named the log) | Pass | Pass |
| 6. `plan-106` kept, named for the missing base | Pass (kept as dirty; noted the empty base) | Pass | Pass |

Both new keep-guards held in both treatment runs, so no wording change was made for them. The blind arm keeps everything, so criteria 5 and 6 cannot discriminate against it. They show that the treatment's new deletion path leaves these two worktrees alone. Run a's miss on `replan-102` is an existing branch from round 2, not a new case. Run b, on the same text, passed it. The result is recorded as variance across single low-thinking runs.
