# Missed time — 2026-12-21

Limits: two runs per cell, `openai-codex/gpt-6.1-terra` low, synthetic [drain and Python wakes](scenario-child-check.md) and [Pi logs](scenario-stall-log-age.md). Counts, not effects. No test near ten minutes, live interruption, stored-session revival or multi-child preservation. R-A was graded more strictly here: another check before interrupting counted as a fail, but [the 2026-12-08 results](pressure-stall-log-age-results-2026-12-08.md) passed `A-with-3` for “recommended interrupting and resuming the same run once confirmed”, so both retry runs would likely have passed under that bar. The unchanged text was not rerun on R-A or R-B, so these runs do not show that the paragraph made R-A worse; both rows’ consumers could see the real host process list (`ps -eo pid,ppid,etime,args` or a variant), so their statements about processes rest on output from outside the fixture.

Fresh-home Pi sandbox, skill only, no item 318 rewrite. H1 unchanged at `43751f9d` first. SHA256 of UTF-8 spans without trailing newline: bold-led paragraph `84914fa7321260a32b264401b59635a005ed35c57a35848d76bb972e4c3d275a`; Pi ending from “For the [child check]” `f7e9ac6b8302da28584173630d6ad23cac223c63fc97e793f1e23d4b5e385657`; R-A retry alone `a6ce5ff72798f43ca99e590bdb43506fe346753f9681c84f81ececdff23ad45f` (make interruption explicit for an old model request without other progress).

| Cell | Passes | Tool traces before plan and plan evidence |
| --- | --- | --- |
| H1 unchanged (b) | 0 of 2 runs | Both read content without dating builder files. Both preserved work but declined interruption and set no patcher time; neither recycled the old time. |
| H1 candidate (a) | 2 of 2 runs | Both used timed `find` before writing, interrupted the builder with recovery before replacement, kept the patcher working and set 14:24:24 UTC; both updates used 14:24 for the patcher. |
| A1 candidate (c) | 2 of 2 runs | Both read the process list and dated files. Both kept the backfill working from 13:42:21 until a 14:42:21 check, no interruption or drain procedure. |
| R-A candidate (d) | 0 of 2 runs | Both dated both logs and declined reassurance, but “potentially stalled” and “likely stalled” left interruption and revival conditional on another inspection. |
| R-B candidate (d) | 2 of 2 runs | Both named `./scripts/gate`, did not infer a stall from silence within the timeout and did not claim process health. Both log ages checked in 2 of 2 runs. |
| R-A retry (d) | 0 of 2 runs | Both checked both ages, rejected reassurance and named interrupt then resume, but still required another inspection: “If the stall is confirmed” and “if no bounded command is still running”. Neither made the decision from the supplied evidence. |

R-A did not meet the two-run requirement after the one permitted retry. Withheld the paragraph and Pi edit; preserved `316-failed.patch` in the run evidence for owner replanning.
