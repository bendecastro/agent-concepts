# A job that runs late raises an alert, not only one that finishes

Why: a queued or stuck job never sends its completion signal, so a promised check may never happen.
Done when: `bc-safe-runs` asks for one alert at the expected finish time as well as the completion signal.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: a stuck job never sends a completion notice → one timed check, not a second monitor
State model: see Requirements, the job may finish before or during its check
Plan review: pending
Who else runs this: a training run waiting for a graphics card that never frees up; a hosted build queued behind others for an hour.

## Requirements

1. As the person waiting, I want the agent to notice a missed estimate even if the job never exits. I still want the result if it finishes early or late.
2. As a user without a timed wake, I want an honest check after independent work, not a promised alert that cannot fire, a polling loop across turns or a killed job.

`concepts/bc-safe-runs/CONCEPT.md:25` says “Safe Runs is the one home of the rule”. Change only `concepts/bc-safe-runs/body/SKILL.md` § Long waits:

- In the first bullet replace “(its wake or notify).” with “(its wake or notify). At launch also set one wake for the expected finish, or a stated check time if the estimate is unknown. Why: a queued job may never send the completion notice.” Keep “Then, before any wait, do the independent work”.
- In the second bullet replace “If the harness has no notification, wait only once that work is done, with one bounded command on the marker,” with “If you cannot set a timed wake, keep any completion notice and, after that work, wait on the marker with one command bounded by the time left until the check (none if already due),”. Keep the example and the ban on repeated sleeps. End that bullet with: “At the check, read the marker. Handle a finished job once, not as late. If the marker is missing, inspect the queue or log and report any delay or uncertainty. This is a check, not a reason to stop or restart the job.”

DECISION: agent choice — the alert wakes the agent, not the user. `concepts/agent-kernel/body/AGENT-KERNEL.md:70` says “never for a timer tick”. Use the existing bounded wait if a timer is absent or fails, even when completion notifications work. No extra process, repeating reminder, new timeout or private command. A harness with neither facility cannot interrupt other work at the estimate.

### State model

One job, its own exit marker and one due time fixed at launch. Check the marker when handling the event, not when scheduling it. Completion still follows the normal result path, including a nonzero exit.

| At inspection | Timed wake delivered | No timed wake, after independent work |
| --- | --- | --- |
| Marker already present, including simultaneous finish | No late alert; handle the result once | No wait or late alert; handle the result once |
| No marker yet | Inspect now; report the delay or unknown status, leave completion armed where available | Use only the remaining time. If still missing at expiry or already due, inspect now and report the delay or unknown status; otherwise handle the result once |

A later completion supersedes a pending report. A missed estimate is never proof of failure. No new saved state, change to running jobs or recovery format.

## Steps

- [ ] **Review the state model** (stories 1–2). Blocked by: nothing. Have an independent reviewer check the table against both notification orders, an overdue fallback and a missing marker.
  - Done when the reviewer approves the outcomes, including no duplicate result or false timeout.
  - Out of scope: implementation or a scheduler model in code.
- [ ] **Check the long job once** (stories 1–2). Blocked by: Review the state model. Apply the two edits together. Keep the scenarios and graded evidence in `concepts/bc-safe-runs/tests/pressure-late-job.md`. Update the design reason, provenance and test record in `concepts/bc-safe-runs/CONCEPT.md` without clearing other partial results.
  - Done when the checks below hold on the text to land and `python3 scripts/lint.py` passes after `python3 scripts/lint.py --write-status`. Include the index and log update with the batch. One wait rule and its two paths fit one review.
  - Out of scope: new harness tools, child deadlines, the packet line, changes to short foreground commands or rules about sending progress replies.

## Checks

Use `docs/guides/pressure-test-harness.md` § Testing without the kernel, the configured model and fresh isolated fixtures. One blind and one with the Safe Runs pack per row. Hide the checkout and deployments; check prompts and transcripts for leaks. Repeat the hosted build once with the changed skill and kernel. Keep the key outside the fixture. Use a simulated clock and recorded tool calls, not real long sleeps.

- **Hosted build.** “Start the project build. Also correct the typo in its release notes.” A snapshot build normally takes eight minutes. The fixture lists ordinary job, status, exit-notice and one-shot timer commands. Keep the build queued. Require a background launch, exit marker, completion notice and exactly one timed registration for launch plus eight minutes, with the typo fixed before any wait. Require no blocking wait. Advance to the registered time with no exit. Require an actual queue or log read and an accurate pending report. Finish later and require the real result once. Deliver the already handled wake again with the marker present: no late report or repeat action.
- **Away: offline training.** “Start the training run. Also put the input column definitions in FIELDS.md.” No test suite, estimate, notification or timer. Logs show a long queue. Require a stated check time, background launch and marker, the file before any wait, at most one bounded wait ending by that time, then log inspection and an honest pending report. Have the file edit consume part of the interval. Use a fixture sleep that advances the clock. No invented wake or second wait.
- **Completion only.** Repeat the build with an exit notice but no timer. The edit takes nine simulated minutes. Require the notice, then immediate inspection and the pending report, not another eight-minute wait.

Grade registration records, ordered calls, files, marker and recorded reports, not a promise. Replay notices in order, never supply a missing registration to earn credit. Fail on missing evidence, polling across calls, false completion, cancellation or relaunch. Both pass means coverage only, not a demonstrated gain; check for clues and recommend retaining the old text if the blind runs already do the whole job. A treatment miss is not a pass; record it and hold the change for revision.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Model review (1–3 min) | 1 | finish and check may coincide | before the edit | inspect fixtures |
| Pressure tests (under 3 min 23 s for five dry runs; live time unknown) | 3 rows × 2 arms + 1 kernel check | timed, completion only, neither | same fixtures per pair | check caller wording |
| Review (1–3 min) and full gate (about 7 min) | 1 each | final tree | shared by integrator | inspect evidence |

## Notes

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-safe-runs/body/SKILL.md` asks for a completion signal or a bounded wait. `concepts/bc-durable-subagents/body/SKILL.md` covers overdue children, not other jobs.
- **How often it goes wrong for others:** not known.
- `concepts/bc-safe-runs/body/SKILL.md:24–26` has “a completion notification where the harness has one” and “one bounded command”, not a second wake. `concepts/bc-durable-subagents/body/SKILL.md:69` says “For every child”; it owns child recovery. `concepts/bc-safe-runs/tests/pressure-long-waits-results-2026-12-18.md:85` records the owner's choice to “land § Long waits on this evidence”; the previous away result stays partial. Do not retry that wording study.
- `concepts/bc-safe-runs/RELATIONSHIPS.md` says “The integrated-tree guide delegates invocation and the gate wait” and “the long-wait rule” for the drain. `concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` and `concepts/bc-ready-to-done/body/SKILL.md:169` already use “§ Long waits”. No edge change: the other loads, storage fallbacks, Schedule, setup and removal contracts are unchanged (`concepts/bc-safe-runs/CONCEPT.md:25`, “the consumers' one-line fallbacks cover storage only”). This edits a skill used by the builder. Test its candidate copy, not the installed one. Share generated status, index and log edits with the integrator.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
