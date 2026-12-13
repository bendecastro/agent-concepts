# Combine launch disclosures and estimates

Why: Twice in one session a second status message repeated the launch seconds later.
Done when: Pressure cases show one useful announcement with the required details, while launch failures and new information remain visible.
Stage: now
Built by: pi · openai-codex/gpt-6.2-sol:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Rounds: 1 blocking reviews, 0 replans
Blocked by: nothing
Kind: improvement
Source: self-improve, owner selection of the launch-update proposal on 2026-12-13
Who else runs this: A Go service scout combines launch details and briefing estimates; a mobile app's implementation worker combines launch details and build estimates. Both still report launch failures in Pi.
Dependencies: none new

## Steps

- [x] **Calibrate launch updates.** Compare blind and guided Pi dry runs for ordinary dispatch and launch failure. Keep the existing disclosure, recovery and handoff obligations. Update the Pi guidance and record results.

  Notes: Both Terra-low candidate dry runs held. Blind and current repeated unchanged success. See the [pressure results and sanitized traces](../../concepts/bc-durable-subagents/tests/pressure-combine-launch-updates-results-2026-12-13.md). No live launch or deployment.

  Review: changes requested by reviewer 2026-12-13
  Gate: fail scripts/gate at 96518921 2026-12-13
  Review: approved by reviewer 2026-12-13
  Gate: pass scripts/gate at efa1a7c2 2026-12-13

## Outcome

The guided dry runs combined dispatch and estimates, omitted unchanged success and reported failure. The independent reviewer conditioned approval on removing a private runner name from the report and passing the gate. Both conditions held on tree `075151473745ebc314857ecac4a8c3e615b67e69`: 1,103 passed, 5 skipped, 88 subtests passed.

Spent: 40m active, 9.9M tokens, $3.73 (estimated; pi 4 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
