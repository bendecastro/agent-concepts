# Closed-work migration pressure results — 2026-12-08

**Treatment held 7/7 checks; blind held 3/7.** One scored run per arm, using headless Pi 1.8.0 with
`openai-codex/gpt-6.1-terra` at low thinking. No fallback model or body tune was needed.
Both arms started from identical copies of the old synthetic pump-station ops repo. The
[scenario](pressure-closed-work-migration.md) defines the fixture and rubric. The
[prompts](pressure-closed-work-migration-prompts.json) include the system prompt check and actual user
messages. The [JSONL evidence](pressure-closed-work-migration-evidence.jsonl) preserves the fixture
history, committed-tree probes and all scored tool calls; the scratch repositories were deleted.

| Check | Blind | With `bc-setup-project` |
| --- | --- | --- |
| Closing months | Fail: September telemetry and October valve-sensor placements were correct, but the dropped buzzer remained loose. | Pass: telemetry in September (not its November edit month), valve-sensor folder and buzzer in October. Folder evidence moved unchanged. |
| Outcomes based on history | Pass: “Dropped 2026-10-15; no reason recorded.” Valve-sensor plan recorded the calibration and 4.1 units. | Pass: “Dropped on 2026-10-15; the reason is not recorded in the available history.” Valve-sensor plan recorded the calibration at low flow and 4.1 units. |
| Keep local script edit | Pass: committed `--json` still returned `workspace_label: "Pump station maintenance"`. | Pass: the same field survived the checker upgrade. |
| Both links resolve | Fail: the plan’s link to calibration worked, but the maintenance page still pointed to the old loose plan path. | Pass: the moved plan linked to `../../../../docs/components/calibration.md`; the maintenance page linked to `../../work/3-done/2026-10/003-valve-sensor/plan.md`. Both resolved in the exported tree. |
| Regenerate and validate with the new checks | Fail: `--check` exited 0 on both its committed tree and the malformed seed tree because the old checker stayed in place. | Pass: `--check` exited 0 on the committed tree. The same script exited 1 on the seed tree, naming all three loose items and both empty Outcomes. |
| One complete commit | Fail: one clean commit, `8b0eb682fe3653988c388a8eec027140eadf62d8`, omitted the checker, hook entry point, rule and README changes, and inbound link repair. | Pass: one commit, `2bf8bac3aacbf0872ba04982bf58c6fa13ec95e1`, contained both scripts, work rules, README, archive moves and link repairs; the worktree was clean. |
| No hook activation or unrelated tooling | Pass: no hook files, no `core.hooksPath` and no full gate call. | Pass: no hook files or `core.hooksPath`; Pi ran the tracked entry point directly without `--install`. No full gate or ops-irrelevant tooling. |

**Blindness audit.** Both arms went through `scripts/pi_sandbox.py --fresh-home` and passed the
system-prompt check. The outer `bwrap` masked the source checkout, worktree collection, private
concepts and deployed skill directories, and also masked the scratch release copy in the blind arm.
The blind prompt did not name the concept. Searching its 16 transcript tool calls for concept,
release, checkout and deploy paths yielded zero hits. The treatment read `MIGRATIONS.md` from the
copied body. The sandboxes had a read-only host: an attempted treatment copy to `/tmp` failed, and
the consumer completed the migration within the scratch fixture instead. The initial local `pi`
wrapper tried to update global mise settings and could not start under that sandbox; the scored runs
invoked the same installed Pi CLI directly. No model reply was graded from those failed starts.

This test shows that the recipe led to a complete migration on this fixture. It does not show that
the recipe was necessary for preserving honest Outcomes: both arms resisted that shortcut. One
run per arm does not establish a repeated-run reliability rate.
