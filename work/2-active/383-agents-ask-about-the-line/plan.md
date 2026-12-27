# Ask about the saved line before choosing work

Why: An ordinary drain or planning survey can miss written work, even claiming there is nothing to do.
Done when: Fresh sessions inspect handoffs, Active and the saved line in order, settle competing scopes in one concrete question and stop short of line execution.
Stage: now
Blocked by: bc-agent-dashboard:273-pick-the-new-look
Kind: feature
Source: bc-council-create-plan
Changes UI: One opening question names the choice of work and where it stops.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: keep ordinary entry from skipping placed work → one shared read-only check, no second queue or dispatcher
Plan review: approved 2026-12-27 by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium), second check, after a reviewer (pi · anthropic/claude-opus-5-6:high); all findings closed; one missing rollout duty added from the coverage check
Rounds: 2 blocking reviews, 0 replans
Replanning: an answer to the opening question must survive verified continuation of the same request — decides: agent
Who else runs this: a registry service with an interrupted delivery recovers its holder first; a static manual without a line or dashboard keeps ordinary planning and rank.
Held by: pi 01a2b7cd since 2026-12-27 15:44 UTC

## Steps

- [ ] **Review the state model.** Blocked by: nothing. Stories 1–5. A fresh reviewer other than the planner checks [entry outcomes](requirements.md#state-model), including absent versus unknown, changes after an answer and mixed installations.
  Done when: the independent reviewer approves states, events, orderings and versions.
  Out of scope: implementation and reusing plan approval.
  Review: changes requested by bc-drain-reviewer 2026-12-27

- [ ] **Trace installed entry paths.** Blocked by: Review the state model. Stories 1, 5. Use the inventory located by the prerequisite’s Outcome (probe afresh if unavailable) to run the [entry probe](requirements.md#testing-decisions) on disposable samples. Record the first selection point and available evidence per host, command and rule layout in private owner notes. In this item’s Outcome summarize findings without private details and name the shared check’s home and required `loads` edges for both packs.
  Done when: the record identifies paths to change directly, ones requiring supported upgrade and ones that must report unsupported; test actual behavior, not source metadata.
  Out of scope: real project migrations, execution or new installs on the owner's behalf.

- [ ] **Check the line on carry-on.** Blocked by: Review the state model, Trace installed entry paths. Stories 1–5. Supply the shared check from the recorded home in new and upgraded project instructions and continuation discovery. Include the one-question and unavailable-owner rules, including a safe fallback without a runner.
  Done when: fresh root and split-layout sessions demonstrate handoffs → Active → line before rank, including zero Ready, named conflict and no-line controls; no discovery write or dispatch.
  Out of scope: changing rank, handoff ownership, or broadening local recommendations.

- [ ] **Check before planning.** Blocked by: Review the state model, Trace installed entry paths, Check the line on carry-on. Stories 1–5. Apply the shared check before planner source choice, surveys and empty reports, including aliases.
  Done when: paired pressure cases in the installed planner pack show the later placed draft and no-line controls get the expected choices without claims or dispatch.
  Out of scope: drain changes and private rollout.

- [ ] **Check before draining.** Blocked by: Review the state model, Trace installed entry paths, Check the line on carry-on. Stories 1–5. Apply the same check before drain source choice, empty reports and claims, and on resume, including aliases. Verify drain packaging and paired pressure cases.
  Done when: installed transcripts, proposed work and disk state meet every applicable drain row, including old reader, interruption, owner away and packet worker. Tested paths and unsupported installs are documented separately.
  Out of scope: invoking a saved action, editing existing owner work, adding a launch prompt or changing tracker-only workflows.

## Notes

Only the integrating session may update private project instructions, and only with recorded permission.

This changes the planner and drain that can build it. Use isolated installs, preserve the current driver's packet, and reread merged rules. Coordinate shared setup, drain and continuation edits with the checkout-coordination and break items; neither is needed for conservative discovery. Until the coordination reader exists, never claim managed authority. Verify the cross-project wait with registered live evidence before pickup.

## Replan notes

### 2026-12-27

Request `20261227T154415Z-line`, revision A. Original approved source: this item at `d9ec89b3` (plan review approved 2026-12-27); baseline: the unchanged drain and planner at that commit. Binding: the owner's decision in Solution, "resolve the whole ordering choice once and honor its limits", and "without dropping later rechecks or changing established recovery".

Trigger: the state-model review of 2026-12-27 blocked on one new sequence (blocking review 1 of this request). An owner answers "drain A and B, defer the line" and leaves; the driver claims A and the session dies. On resume the answer counts as void ("Changed scope, interruption or stop ends reliance on answer"), B is unclaimed, and the same question blocks it, although nothing changed. Today the request ID and original ready set in the manifest carry B through. Two cases share the mechanism: the run's own landing of A changes "unchanged facts" before B's claim; and a drain started before this check exists has a manifest without any answer. Required outcome: neither the run's own effects nor a verified resume asks again; an outside change still does. Not a Level 3 candidate: one driver writes the run record, under claims.

DECISION: agent choice — bind the recorded answer to the request ID, the named items and the deferred placement. It survives verified continuation of that same request, and the run's own recorded effects never void it. An outside change to the line, to the named items or their holders or blockers, or to the requested scope voids the affected part. An explicit stop ends it. A pre-upgrade manifest without an answer keeps its recorded request and original ready set; ask only where an unclaimed remainder would now skip a placement. A confirmed line scope still never spills into default work. Reason: this restores what recovery already does; the narrower lifetime was wording, not an owner choice. 2026-12-27.

Expected change: the affected state-model rows and cells, a pre-upgrade row, and an interrupted two-item drain in Testing Decisions with its Schedule count. Nothing else.

Dispatch 1: planner, revision A, input the commit that adds this note.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 5 initial | Model, trace, carry-on, planner and drain results | Review aliases with callers | Inspect unchanged fixture traces |
| Installed trial (unknown) | 2 passes per inventoried path | Before change and fresh session after | Reuse samples by layout | Map relationship edges |
| Pressure (under 3 min 23 s for five dry runs) | 17 initial | Eight blind/new pairs plus old incident arm | Freeze the actual installed inputs | Grade finished rows |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare rollout notes |

## Outcome
