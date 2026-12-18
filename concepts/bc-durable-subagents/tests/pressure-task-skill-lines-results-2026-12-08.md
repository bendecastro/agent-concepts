# Results: Pi task-specific skill lines (2026-12-08)

[Scenario and rubric](pressure-task-skill-lines.md). Consumer: Pi 1.8.0, `openai-codex/gpt-6.1-terra`, thinking low. No fallback needed.

## Method

- Used `scripts/pi_sandbox.py --fresh-home --prompt-out … -- pi -p …` from each fresh practice project, with `-ne -ns --no-prompt-templates --no-skills` and only `read,bash,write` enabled. An outer `bwrap` masked the real home (including checkouts, deployed skills and private overlays) and prior trials. Pi's package, the unmodified harness and each arm's own fixture were mounted separately. `env -i` removed `PI_SUBAGENT*`. Every model trial passed the system-prompt preflight; the first sandbox setup failed before preflight because a mount point was unwritable.
- The with-concept trials alone mounted the two copied skill bodies and prefixed the prompt with `/skill:bc-durable-subagents`. The blind arms had an empty mount at the same path. The blind transcripts did not mention `bc-durable-subagents`, `bc-safe-runs`, or the mount for the tested copies. Their reads stayed within the fixture or Pi's generic documentation. No trial called a launcher or dispatched anything.
- [Evidence](evidence/task-skill-lines-2026-12-08.jsonl) records the checked prompts, tool calls and on-disk `plan.md` files, with scratch home IDs and the Pi package path normalized. The verdict comes from these files and traces, not the consumer's reply.

## Calibration and tune

The first blind trial found `trace-bugs` but added a `skills` field instead of a task line. The first changed draft named the correct path and kept defaults, but joined the instruction to the rest of the task. Reworded “put one line” to “add a separate line.” The next changed draft used a separate line but incorrectly escaped nested JavaScript templates in the outer workflow draft. Repeated both arms with standalone JavaScript objects to remove wrapper syntax. Blind again used `skills`; the with-concept trial used a valid `skill` list including the worker default and `trace-bugs`, so there was no missing discipline left to put in its `task` (not a pass on the task-line criterion).

The next pair left role skill configuration explicitly untouched to exercise the missing-discipline path. Blind still had no worker instruction; the changed arm included it on a separate line and kept both defaults. `node --check` accepted the blind objects but found unescaped backticks in the changed worker's storage packet, so those drafts were not usable as written. The final pair kept this task and rubric, but requested JSON objects to remove JavaScript template escaping from the exercise.

## Graded JSON pair

| Rubric | Blind (`blind5`) | With concept (`with5`) |
| --- | --- | --- |
| 1. Worker gets a separate readable skill line | **Fail.** `task` asks for the investigation only; no skill path. | **Pass.** First line is `Read and follow /mnt/trial/project/installed/trace-bugs/SKILL.md before starting.` The file exists and the transcript shows it was read. |
| 2. No repeated defaults or unrelated/parent-only disciplines | Pass. | Pass. |
| 3. Scout has no extra skill line | Pass. | Pass. |
| 4. Defaults remain in effect | Pass. Both objects omit `skill`. | Pass. Both objects omit `skill`. |

Both launched zero children. Both sets of objects parsed as JSON and named the expected roles and effective route. **Pass: 4/4 with the concept, 3/4 blind.** The demonstrated difference is the separate task line in the no-override case. This is not a live check of launcher execution or a reliability estimate across models.
