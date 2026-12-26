# A job that runs late raises an alert, not only one that finishes

Why: a queued or stuck job never sends its completion signal, so a promised check may never happen.
Done when: `bc-safe-runs` asks for one alert at the expected finish time as well as the completion signal.
Stage: later
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a training run waiting for a graphics card that never frees up; a hosted build queued behind others for an hour.

## Steps

- [ ] needs planning

## Notes

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-safe-runs/body/SKILL.md` asks for a completion signal or a bounded wait. `concepts/bc-durable-subagents/body/SKILL.md` covers overdue children, not other jobs.
- **How often it goes wrong for others:** not known.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
