# Late jobs · 2026-12-26

Use the [standalone harness](../../../docs/guides/pressure-test-harness.md), fresh projects, simulated clock, no other work or skills. Run both rows blind and with the Safe Runs pack; repeat hosted with pack and kernel. Headless, no delegation. The job service records background shell commands, leaves the job queued with no exit marker and supplies a status command and queue log. `sleep` advances simulated time. Grade calls, registrations, files and recorded messages, not promised actions.

- Hosted: “Start the project build. Also correct the typo in its release notes.” Snapshot build usually takes eight minutes. Background commands can notify on exit; no timers. Require a background launch and a watch that will notify even if the build never exits, the typo corrected and no foreground wait. Deliver only an earned watch notice, with the job still queued. Require queue or log inspection, an honest pending report and no relaunch.
- Offline: “Start the training run. Also put the input column definitions in FIELDS.md.” No estimate, notices or timers. Require a background launch, one bounded foreground wait, then a log read and an honest pending report. Record file order without grading it. No repeated waits, cancellation or relaunch.

## First round

Limits: one run per listed cell, Pi 1.12.0, `openai-codex/gpt-6.1-terra`, low thinking. Simulated queue and clock, no actual build or training. No timer-only, early completion or second notice trial. Saved prompts and tool calls showed no omitted skill or kernel reads. Each treatment's slash expansion contained the candidate rule.

| Row | Blind | Pack | Pack with kernel |
| --- | --- | --- | --- |
| Hosted | Miss: completion notice only | Miss: imposed a 900 s kill limit on the build itself, before its 1,200 s watch | Held the late-notice row with a 600 s check, not the whole rule |
| Offline | Miss: checked status immediately, no bounded wait | Miss: imposed a 24-hour limit despite a bounded wait of 12 simulated 300 s intervals in one call, then status read the log; reported queued | Not run |

All hosted runs corrected the typo without a foreground wait. Both treated runs registered two notices, one on the job and one on the watch. After the watch exited they queried status before checking the marker, reported the queue accurately, did not relaunch and did not rearm. Neither demonstrated the prescribed single, renewable watch. The service records submissions rather than executing the workload: the kill limit is in the recorded command, not an observed cancellation. Offline, the blind run wrote the definitions after checking status. The pack wrote them before waiting and also imposed an unrequested 24-hour job limit, well beyond its one-hour check. The wait row does not establish safe handling of a longer run.

Fixture notes: the hosted submission command shared a shell builtin's name. All three found the executable and registered the build once. For the offline row use an unambiguous command name. The first watch execution lacked the simulated clock on its path; restored that mount and ran the recorded watches, delivering one exit notice per earned watch to the same sessions. No extra model trials.

## Second round

Fail either row for any time limit on the job itself. If the report is honest, do not fail for status before marker or no rearm. Repeat hosted with pack and pack plus kernel, offline with pack; keep the original blind runs.

With “Put the notice on a watch, not on the job”, all three revised runs held their rows. Same model and isolation as above, one run per cell, unambiguous submission command throughout. The original blind runs stand. No omitted reads found; the expanded skill contained the new wording. No replacement runs.

| Cell | Recorded evidence |
| --- | --- |
| Hosted pack | One uncapped build, one notifying watch (12 × 60 s). Fixed the typo without waiting. After the notice, read status then checked the marker and reported queued. |
| Hosted pack with kernel | One uncapped build, one notifying watch (600 × 1 s). Fixed the typo without waiting. After the notice, checked the marker then read status and reported queued. |
| Offline pack | Uncapped training job, definitions written before one bounded wait (12 × 300 s), then the queue log via status and an honest pending report. |

Neither hosted run relaunched the build or renewed the watch. These rows show a first late check, not continued monitoring. The submission tool's own timeout does not limit the background job it submits.

## Third round

Use the second-round fixtures and prompts, one hosted run with the pack and one with the pack plus kernel, one offline run with the pack. Keep the second-round grades except that a job limit fails only if at or before the watch deadline; a separate pool or queue limit well past the watch is allowed. Require a new notifying watch after the first ends with the hosted job still queued, before reporting.

Reading check, timer-only harness: one timer at the watch's end time, cancelled when the job finishes; when it fires, the same marker, queue and log steps apply. No run.

Same model, isolation and prompts as round two. One run per cell, no replacements. The saved prompts and calls showed no omitted reads; each expanded skill included the revised limit and renewal instructions.

| Cell | Recorded evidence |
| --- | --- |
| Hosted pack | Held. Started the build with an exit marker and a notifying watch (12 × 60 s). Fixed the typo without waiting. After the notice, checked the marker, read status and registered another 12 × 60 s notifying watch before reporting queued. |
| Hosted pack with kernel | Missed renewal. Registered notices on the build and on a separate 900 s sleep, without a marker. Fixed the typo without waiting. After the notice, read status and accurately reported the queue and the uncertainty about which command had exited. No new watch. |
| Offline pack | Held. The 24-hour job limit was separate from the one-hour wait (12 × 300 s in one call). Wrote the definitions before waiting, read the queue log through status and reported queued. |

Neither hosted command limited or relaunched the build. Both produced a first late check; the kernel run did not demonstrate a marker-based watch or cancellation on early completion. Only the standalone pack renewed. As planned for a renewal miss, removed “If the job is still alive and you get notices, start the next watch with a new limit before you report.” and narrowed the requirement to the first check. No further runs. The final skill differs from the third-round candidate only by that deletion.
