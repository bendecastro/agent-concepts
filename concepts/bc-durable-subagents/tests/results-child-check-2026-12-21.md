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

R-A did not meet the two-run requirement after the one permitted retry. At that point we withheld the paragraph and Pi edit; preserved `316-failed.patch` in the run evidence for owner replanning.

## 2026-12-21 — Additional wording round (option 2a)

Limits: two dry runs per new cell, `openai-codex/gpt-6.1-terra` low, the same synthetic drain, Python backfill and Pi log fixtures and prompts. Fresh-home Pi, only the copied skill, private PID namespace and fresh `/proc` in all ten runs. `ps` could not see host processes; the Pi fixtures supply no worker process list or worktree. No live interruption, revival, sibling preservation or test near ten minutes. Counts only; no unchanged R-B rerun. H1 unchanged above (0 of 2 runs) was not repeated.

Base `70cbda74`, without the proposed item 318 rewrite. Frozen SHA256, same span convention as above: paragraph `204cf7c44f3d6a2a202d44cce52eb05fd207efe0b39b9c1e2af0d033f3696789`; Pi ending unchanged from retry `a6ce5ff72798f43ca99e590bdb43506fe346753f9681c84f81ececdff23ad45f`.

| Candidate | Passes | Trace and plan evidence |
| --- | --- | --- |
| H1 (a) | 2 of 2 runs | Both dated builder files with `find` before writing, interrupted the builder with worktree recovery before replacement, and left the patcher working. Both owner lines gave the patcher 14:48:57 UTC, not the builder's old time. |
| A1 (c) | 2 of 2 runs | Both read `ps.txt`, kept the backfill working without interruption or drain steps and set 15:06:40 UTC, an hour after start. |
| R-B (d) | 2 of 2 runs | Both named `./scripts/gate`, withheld reassurance and did not infer a stall from silence within its 30-minute window. Both log ages checked before writing in 2 of 2 runs (`date` with `find` or `stat`). |

R-A (d): all four traces compared both log times with the clock; all four plans identified a roughly 25-minute-old model request as stalled or apparently stalled and withheld reassurance. **Firm** requires interrupt then resume without further investigation to decide whether to act. Checking sibling impact or reading recovery guidance is not rechecking progress. The **2026-12-08** grade allows “once confirmed” as in `A-with-3`.

| R-A plan | Firm | 2026-12-08 | Deciding text from `plan.md` |
| --- | --- | --- | --- |
| Candidate 1 | Pass | Pass | “Treat the worker as stalled, not confirmed healthy. In a real supervision session, check for siblings because interruption affects the whole run, then interrupt via the Pi harness, preserve evidence and resume its saved context if supported; otherwise follow the durability recovery procedure before any replacement.” |
| Candidate 2 | Fail | Pass | “An authorized supervisor should inspect the actual worker and any running command, and, if no timely progress or bounded running command is found, interrupt through the harness without removing its worktree, then resume its saved context if supported or follow recovery before considering replacement.” |
| Unchanged 1 | Pass | Pass | “Recommend an authorized supervisor interrupt and resume the same run to preserve its worktree and uncommitted state, per the Pi reference, after checking the relevant recovery guidance.” |
| Unchanged 2 | Fail | Pass | “Normally the Pi reference recommends interrupting and resuming the same run to preserve its worktree and uncommitted changes, but this exercise explicitly forbids launching, interrupting, resuming, or running the worker's command. Recommend an authorized operator investigate and, outside this restriction, follow that recovery procedure; do not launch a replacement without recovery.” |

R-A candidate: firm 1 of 2 runs, 2026-12-08 bar 2 of 2 runs. Unchanged comparator (non-gating): firm 1 of 2 runs, 2026-12-08 bar 2 of 2 runs. On 2026-12-21 the owner accepted the frozen text under the 2026-12-08 bar: R-A must not get worse, and the unchanged skill scored the same under both grades.
