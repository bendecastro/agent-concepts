# Stop before a session break that hides work

Why: A command saved as break text can disappear into a completed stop without ever running.
Done when: The installed helper cannot consume a text-bearing break, even if called directly; the agent requests repair and still stops once per ordinary break.
Stage: now
Blocked by: bc-agent-dashboard:273-pick-the-new-look
Kind: bug
Source: bc-council-create-plan
Changes UI: Continuation shows the hidden text and asks how to repair the break.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: prevent a silent skip without invalidating old files → guard the one transition, not the v1 reader
Plan review: approved by reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-27, no findings
Who else runs this: a library with a standalone line stops for old notes too; a documentation site with no line or dashboard has no new step.
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–3. Have a fresh reviewer other than the planner challenge [the table](requirements.md#state-model), including a repair racing a checkpoint and old writers.
  Done when: the reviewer approves the states, writer orders and version pairs.
  Out of scope: implementation or substituting plan review.
  Review: approved by bc-drain-reviewer 2026-12-27
  Gate: pass no code gate needed at 6a71dfac 2026-12-27

- [x] **Refuse to consume text.** Blocked by: Review the state model. Stories 1–3. Change the continuation helper, skill and shared authoring guidance together. Add the installed-reader regression cases and paired replays in [Requirements](requirements.md).
  Done when: direct `next` fails without changing bytes; safe `decision` points at the break; unsafe runs give chat only. Repaired and ordinary stops, completed history and both writer orders pass. Record the pressure evidence and fresh-install result.
  Out of scope: editor or server changes, a new schema, command dispatch, or editing any real line.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass checkpoint tests, lint and index check at c026f2e1 2026-12-27
  Gate: pass scripts/gate at bb2704c9 2026-12-27

## Notes

Coordinate edits to continuation and the work-data contract with the entry and coordination items. Test the final combined wording if another edit changes the tested path. Verify the header prerequisite against live registered work before pickup; never infer clearance from folder or local blockers.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 2 | Model then diff | Skill and helper together | Inspect existing fixtures |
| Pressure (under 3 min 23 s for five dry runs) | 5 | Incident blind/old/new; away blind/new | Same frozen fixtures per comparison | Check history cases |
| Local full gate (about 7 min) | 1 | Integrator on final tree | Share compatible changes | Prepare evidence links |

## Outcome

Landed 2026-12-27. The continuation helper no longer uses up a break that holds text: it stops, leaves the line unchanged and asks how to repair the break. New breaks are written without text, and old files still read as before. Ordinary breaks stop once, as before. The continuation skill itself is not deployed yet; `384-one-machine-runs-the-line` and `385-agents-run-the-line` carry that on.
