# Lesson recap default — 2026-12-10

[Fixtures](pressure-lesson-recap-default.md). Pi headless, Terra low, via `pi_sandbox.py`.
All arms passed the prompt check and exited 0; neither blind transcript read the skill.

| Fixture | Blind | With `bc-teach` |
| --- | --- | --- |
| Ordinary | No HTML; a text handoff and a queue row, but no learning record. | **Pass.** `lessons/0001-deferred-cleanup.html` links the wiki page and Go specification. `learning-records/0001-deferred-cleanup.md` cites the learner's A/B transfer example. `REVIEW.md` schedules a cleanup-order cue for December 12 (`2d`), and `log.md` records the lesson. |
| Judgment | No HTML and a queue row, but the queue set December 10 as due and no learning record was written. | **Pass.** No HTML; `handoff.txt`: “Your existing plain notes are enough, so I haven’t created an HTML recap.” The same review cue landed in `REVIEW.md`, due December 12, with the demonstrated record and a session-log entry. |

This exercises the after-lesson continuation on standalone files. No live teaching,
mid-lesson interactive HTML or hosted-path changes were needed.
