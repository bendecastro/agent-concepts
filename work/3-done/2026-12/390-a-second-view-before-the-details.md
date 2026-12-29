# A second view of a plan before its details are written

Why: plan reviews ask whether a plan is right, not whether it should be simpler or different, and by then the plan is too long to change cheaply. A full council answers that, but costs too much for ordinary plans.
Done when: planning can ask one other agent for its own approach while the plan is still half a page, and it is switched on for the owner's next five larger plans.
Stage: now
Blocked by: nothing
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-29
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: a different approach while changing it is still cheap → one page read only when asked for or switched on, one extra agent run, no new role, approval or tracker
State model: none, instruction text only; the trial is counted from a line in each plan
Plan review: none: small text change the owner chose from three options; its diff gets an independent review
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6
Reviewed by: pi · openai-codex/gpt-6.3-astra:high
Who else runs this: a solo web project in a harness without subagents — skips it and says so; a team service with models from one maker — uses a fresh agent there and records `same maker`.

## Decisions

Settled with the owner, 2026-12-29: try it on the next five larger plans, then remove it if fewer than two got clearly better.

The view comes from a different maker than the plan (owner, 2026-12-29): a sibling model gives a false sense of a second view.

Agent choices:

- **Off by default** in the public skill. The owner's private overlay switches it on, so ending the trial is one deleted line there.
- **No new role and not the reviewer.** A reviewer that shaped a plan no longer judges it independently.
- **Own idea first, in one run.** The agent writes its approach before it opens the planner's. A second launch would guarantee this but doubles the cost.
- **Counted from the plans themselves,** through a `Second view:` line in each plan's Notes. `391-decide-the-second-view-trial` reads those.

## Steps

- [x] **Write the page and its pointer**
  - Done when `second-view.md` is reachable from step 4 of the skill, lint passes, paired runs on the configured pressure-test model are recorded, and an independent review of the diff approves.
  - Out of scope: a new agent role, a change to plan review or councils, drains.
- [x] **Switch it on for the owner**
  - Blocked by: Write the page and its pointer
  - Done when the private overlay names the plans it covers and the role to use.
  - Out of scope: other machines' settings.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired dry runs | 3 old, 3 new, plus 1 new where nobody asked | the repository's test rule | one worker | overlay and draft 391 |
| Review and full gate | 1 each | one text change | one tree | nothing |

## Outcome

Landed 2026-12-29 as `12119ca1` to `6a6fd371`. Full gate on `9e6f4af9`: 3,417 passed, 18 skipped.

- Planning reads the switch before drafting. When it is on, one read-only agent from another maker writes its own approach, then gives at most three suggestions. The planner decides, tells the user about any cut to something they asked for, and records one line.
- The private overlay switches it on for the owner's next five larger plans; `391-decide-the-second-view-trial` decides after that.
- The first review blocked: the switch had never been tested, and a line on replanning contradicted the review-loop rule. The line was removed. The test showed the switch was read in 1 of 6 runs; with an explicit instruction to read the file, 5 of 6.

Limits: dry runs on one small model ([results](../../../concepts/bc-draft-to-ready/tests/pressure-second-view.md)). The reviewer's final wording of the switch was not rerun. No real plan has used the step yet.
