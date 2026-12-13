# Combine launch disclosures and estimates

Why: Twice in one session a second status message repeated the launch seconds later.
Done when: Pressure cases show one useful announcement with the required details, while launch failures and new information remain visible.
Stage: now
Held by: pi 01a26cd0 since 2026-12-13 02:40 UTC
Blocked by: nothing
Kind: improvement
Source: self-improve, owner selection of the launch-update proposal on 2026-12-13
Who else runs this: A Go service scout combines launch details and briefing estimates; a mobile app's implementation worker combines launch details and build estimates. Both still report launch failures in Pi.
Dependencies: none new

## Steps

- [x] **Calibrate launch updates.** Compare blind and guided Pi dry runs for ordinary dispatch and launch failure. Keep the existing disclosure, recovery and handoff obligations. Update the Pi guidance and record results.

  Notes: Both Terra-low candidate dry runs held. Blind and current repeated unchanged success. See the [pressure results and sanitized traces](../../concepts/bc-durable-subagents/tests/pressure-combine-launch-updates-results-2026-12-13.md). No live launch or deployment.

## Outcome
