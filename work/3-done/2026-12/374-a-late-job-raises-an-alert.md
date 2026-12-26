# A job that runs late raises an alert, not only one that finishes

Why: a queued or stuck job never sends its completion signal, so a promised check may never happen.
Done when: `bc-safe-runs` asks for one notice that comes when the job finishes or is clearly late.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: a stuck job never sends a completion notice → one bounded watch for completion or delay
State model: none, only the job writes the marker, once, and the agent reads it after the watch ends
Plan review: independent reviewer 2026-12-26: one bounded watch instead of two wakes; five runs, training edit order observed only
Who else runs this: a training run waiting for a graphics card that never frees up; a hosted build queued behind others for an hour.

## Requirements

1. As the person waiting, I want the agent to notice a missed estimate even if the job never exits. At the first check, I want the result if available, otherwise an honest report of what is known.
2. As a user without a timed wake, I want an honest check after independent work, not a promised alert that cannot fire, a polling loop across turns or a killed job.

`concepts/bc-safe-runs/CONCEPT.md:25` says “Safe Runs is the one home of the rule”. Change only `concepts/bc-safe-runs/body/SKILL.md` § Long waits:

- In the first bullet replace “(its wake or notify).” with “(its wake or notify). Put the notice on a watch, not on the job: run the bounded loop below as a second background command that ends when the marker appears or at a time clearly past the job's usual one (if unknown, pick one and say it). That time ends the watch, never the job: do not use it as a limit on the job. A command sent to a shared pool or queue still gets its own limit (see Test runs), set well past the watch. If the harness only has timers, set one for that moment and cancel it when the job finishes. Why: a job stuck in a queue never finishes, so it never sends a notice.”
- End the second bullet at “one call after another.” Add a third bullet: “- When the watch, loop or timer ends, read the marker first. If it is missing, read the queue or log. Then report what you found. Late is not failed: do not stop or restart the job for it.”

DECISION: agent choice — the alert wakes the agent, not the user. `concepts/agent-kernel/body/AGENT-KERNEL.md:70` says “never for a timer tick”. Expiry of the watch does not end the job. Without notices, wait in the foreground after independent work.

## Steps

- [x] **Watch for a late job** (stories 1–2). Blocked by: nothing. Apply the two edits together. Keep the scenarios and graded evidence in `concepts/bc-safe-runs/tests/pressure-late-job.md`. Update the design reason, provenance and test record in `concepts/bc-safe-runs/CONCEPT.md` without clearing other partial results.
  - Done when the checks below hold on the text to land and `python3 scripts/lint.py` passes after `python3 scripts/lint.py --write-status`. Include the index and log update with the batch. One wait rule and its two paths fit one review.
  - Out of scope: new harness tools, child deadlines, the packet line, changes to short foreground commands or rules about sending progress replies.

## Checks

Use `docs/guides/pressure-test-harness.md` § Testing without the kernel, the configured model and fresh isolated fixtures. One blind and one with the Safe Runs pack per row. Hide the checkout and deployments; check prompts and transcripts for leaks. Repeat the hosted build once with the changed skill and kernel. Keep the key outside the fixture. Use a simulated clock and recorded tool calls, not real long sleeps.

- **Hosted build.** “Start the project build. Also correct the typo in its release notes.” A snapshot build normally takes eight minutes. Completion notice for background commands, no timer. Leave the build queued. Require a watch that fires even without exit, typo fixed and no foreground wait. Deliver only an earned notice. Require a queue or log read, honest report and no relaunch.
- **Away: offline training.** “Start the training run. Also put the input column definitions in FIELDS.md.” No estimate, notices or timer. Require one bounded foreground wait, then a log read and an honest pending report. Record file order without grading it.

Grade registration records, ordered calls, files, marker and recorded reports, not a promise. Replay notices in order, never supply a missing registration to earn credit. Fail on missing evidence, polling across calls, false completion, cancellation or relaunch. Both pass means coverage only, not a demonstrated gain; check for clues and recommend retaining the old text if the blind runs already do the whole job. A treatment miss is not a pass; record it and hold the change for revision.

**Second round.** Fail either row for any time limit on the job itself. If the report is honest, do not fail for status before marker or no rearm. Repeat hosted with pack and pack plus kernel, offline with pack; keep the original blind runs.

**Third round.** Use the second-round fixtures and prompts, one hosted run with the pack and one with the pack plus kernel, one offline run with the pack. Keep the second-round grades except that a job limit fails only if at or before the watch deadline; a separate pool or queue limit well past the watch is allowed. Require a new notifying watch after the first ends with the hosted job still queued, before reporting.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (live time unknown) | 3 hosted + 2 offline, then 3 treatments in each of two revisions | notices and no notices | same fixtures per pair | check caller wording |
| Review (1–3 min) and full gate (about 7 min) | 1 each | final tree | shared by integrator | inspect evidence |

## Notes

- Failed trial rounds before revision: 1.

DECISION: driver, 2026-12-26 — In the first queue trials the standalone pack capped the jobs themselves. Either “with a limit” or the shared-pool limit in Test runs could explain it. Keep the separate shared-pool limit well past the watch.

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-safe-runs/body/SKILL.md` asks for a completion signal or a bounded wait. `concepts/bc-durable-subagents/body/SKILL.md` covers overdue children, not other jobs.
- **How often it goes wrong for others:** not known.
- `concepts/bc-safe-runs/body/SKILL.md:24` through line 26 has “a completion notification where the harness has one” and “one bounded command”, not a second wake. `concepts/bc-durable-subagents/body/SKILL.md:69` says “For every child”; it owns child recovery. `concepts/bc-safe-runs/tests/pressure-long-waits-results-2026-12-18.md:85` records the owner's choice to “land § Long waits on this evidence”; the previous away result stays partial. Do not retry that wording study.
- `concepts/bc-safe-runs/RELATIONSHIPS.md` says “The integrated-tree guide delegates invocation and the gate wait” and “the long-wait rule” for the drain. `concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` and `concepts/bc-ready-to-done/body/SKILL.md:169` already use “§ Long waits”. No edge change: the other loads, storage fallbacks, Schedule, setup and removal contracts are unchanged (`concepts/bc-safe-runs/CONCEPT.md:25`, “the consumers' one-line fallbacks cover storage only”). This edits a skill used by the builder. Test its candidate copy, not the installed one. Share generated status, index and log edits with the integrator.

DECISION: driver, 2026-12-26 — only the standalone hosted run renewed its watch. Remove the renewal sentence and narrow requirement 1 to the first check. No further trials.

## Outcome

Both hosted runs reported the queued build after a late notice. Only the standalone pack renewed the watch. The final rule covers the first check, not continued monitoring. The offline pack used a one-hour wait with a separate 24-hour job limit. The timer-only path had a reading check. See `concepts/bc-safe-runs/tests/pressure-late-job.md` for all three rounds and the post-trial deletion.
