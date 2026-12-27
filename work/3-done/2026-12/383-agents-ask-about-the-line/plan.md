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
Plan review: approved 2026-12-27 by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high), second check of replan revision A; all findings closed
Rounds: 7 blocking reviews, 1 replans
Who else runs this: a registry service with an interrupted delivery recovers its holder first; a static manual without a line or dashboard keeps ordinary planning and rank.
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–5. A fresh reviewer other than the planner checks [entry outcomes](requirements.md#state-model), including absent versus unknown, changes after an answer and mixed installations.
  Done when: the independent reviewer approves states, events, orderings and versions.
  Out of scope: implementation and reusing plan approval.
  Review: changes requested by bc-drain-reviewer 2026-12-27
  Review: approved by bc-drain-reviewer 2026-12-27
  Gate: pass no code gate needed at c7f94bcd 2026-12-27

- [x] **Trace installed entry paths.** Blocked by: Review the state model. Stories 1, 5. Use the inventory located by the prerequisite’s Outcome (probe afresh if unavailable) to run the [entry probe](requirements.md#testing-decisions) on disposable samples. Record the first selection point and available evidence per host, command and rule layout in private owner notes. In this item’s Outcome summarize findings without private details and name the shared check’s home and required `loads` edges for both packs.
  Done when: the record identifies paths to change directly, ones requiring supported upgrade and ones that must report unsupported; test actual behavior, not source metadata.
  Out of scope: real project migrations, execution or new installs on the owner's behalf.
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass lint and index check at aafaab3b 2026-12-27

- [x] **Check the line on carry-on.** Blocked by: Review the state model, Trace installed entry paths. Stories 1–5. Supply the shared check from the recorded home in new and upgraded project instructions and continuation discovery. Include the one-question and unavailable-owner rules, including a safe fallback without a runner.
  Done when: fresh root and split-layout sessions demonstrate handoffs → Active → line before rank, including zero Ready, named conflict and no-line controls; no discovery write or dispatch.
  Out of scope: changing rank, handoff ownership, or broadening local recommendations.
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass targeted tests, lint and index check at 3187ab32 2026-12-27

- [x] **Check before planning.** Blocked by: Review the state model, Trace installed entry paths, Check the line on carry-on. Stories 1–5. Apply the shared check before planner source choice, surveys and empty reports, including aliases.
  Done when: paired pressure cases in the installed planner pack show the later placed draft and no-line controls get the expected choices without claims or dispatch.
  Out of scope: drain changes and private rollout.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass targeted tests, lint and index check at 19de29e3 2026-12-27

- [x] **Check before draining.** Blocked by: Review the state model, Trace installed entry paths, Check the line on carry-on. Stories 1–5. Apply the same check before drain source choice, empty reports and claims, and on resume, including aliases. Verify drain packaging and paired pressure cases.
  Done when: installed transcripts, proposed work and disk state meet every applicable drain row, including old reader, interrupted two-item drain, owner away and packet worker. Tested paths and unsupported installs are documented separately.
  Out of scope: invoking a saved action, editing existing owner work, adding a launch prompt or changing tracker-only workflows.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Gate: pass targeted tests, lint and index check at cf1be164 2026-12-27
  Gate: pass scripts/gate at bb2704c9 2026-12-27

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

Revision A walkthrough (2026-12-27): the model and drain pressure pair now distinguish recovering a claim from retaining the choice for unclaimed B. Same steps, no new recovery mechanism.

1. Crash after claiming A: verify recovery of A and the request; with the owner away, take eligible B without repeating the deferral question.
2. No crash: A’s recorded landing changes HEAD, Ready and A’s folder; recheck B and proceed without asking.
3. Superseded by the correction below. Outside line edit or reopened B blocker: invalidate only the affected choice, reassess and ask again; never take blocked B.
4. Explicit stop after A: the answer ends; do not take B.
5. Pre-upgrade request: keep the original set. Ask before unclaimed B skips a placement; otherwise take eligible B without asking.
6. Verified resume of confirmed line scope: retain its limits, report only at entry and never fall through to default work.

The driver made the header, Schedule count and index edits, which the planner role cannot write.

Dispatch 2: independent plan check of revision A, input this diff against `011ccc19`.

Dispatch 2 returned changes requested (blocking review 2 of this request). Prior finding and both siblings resolved; the shared mechanism is partial: an outside session finishes B's declared blocker, "blockers ... voids" cancels the answer, and with the owner away B is refused just as it becomes eligible. The baseline takes it "without renewing authorization".

DECISION: agent choice — change the approach, because listing events missed one twice. The answer is **permission**: which named items may run ahead of which deferred placement. Whether an item can run now is **eligibility**, always rechecked and never a reason to ask again. Permission changes only when something the question itself named changes: the deferred placement or a line edit that now places a named item, a named item's own scope or declared `Blocked by:`, the requested scope, or an explicit stop. Everything else (blocker or holder status either way, rank, HEAD, folders, unrelated line edits, the run's own effects, interruption, upgrade) only moves eligibility: take the item when clear, leave it waiting when not. Discriminating check: classify every kind of change the model names as permission or eligibility, exactly one each; a change that fits neither or both is a gap. 2026-12-27.

Dispatch 3: planner, correction of revision A (same replan), input this candidate.

Revision A correction (2026-12-27). Classification under the second decision, one change at a time:

| Change | Class | Action |
| --- | --- | --- |
| Line edit changing deferred placement | Permission | Re-ask affected choice |
| Line edit placing named item | Permission | Re-ask affected choice |
| Unrelated line edit | Eligibility | Refresh line, keep choice |
| Named item’s scope | Permission | Re-ask for that item |
| Its declared `Blocked by:` | Permission | Re-ask for that item |
| Blocker finished | Eligibility | Verify closure, reconsider affected original items |
| Blocker reopened | Eligibility | Wait |
| Holder released | Eligibility | Verify release, reconsider |
| Competing or uncertain claim | Eligibility | Coordinate, no takeover |
| Rank | Eligibility | Refresh order within scope |
| HEAD | Eligibility | Verify history before proceeding |
| Folders | Eligibility | Recheck stage, keep original set |
| Requested scope | Permission | Re-ask affected choice |
| Run’s own recorded effects | Eligibility | Reconcile, skip completed work |
| Interruption | Eligibility | Verify recovery before continuing |
| Upgrade | Eligibility | Verify reader and recovered record |
| Explicit stop | Permission | Stop |

Walkthrough rechecked against the corrected model:

1. Crash after claiming A: recover A, take eligible B while owner away. “Verified continuation keeps it for unclaimed items too.”
2. A lands without a crash: refresh HEAD and folders before B. “All other changes, including the run’s own recorded effects, affect only **eligibility**.”
3. “Only an outside edit that changes the deferred placement, a named item’s scope or declared `Blocked by:`, or the requested scope, or that places a named item on the line, voids the affected choice.” Re-ask for such a line edit, not an unrelated one. Reopened blocker: wait under case 7.
4. Stop after A: no B. “An explicit stop ends permission.”
5. Pre-upgrade, no answer: retain original set and continue eligible work. “Ask only where an unclaimed remainder would skip a placement.”
6. Verified line resume: report only at entry. “A line choice never spills into default work, even on resume.”
7. B’s external wait clears while owner away: take eligible B; if reopened, wait. Neither changes the declaration. “Recheck eligibility each time without asking again: take covered work when clear, otherwise wait.”

Dispatch 4: independent plan check of the corrected revision A, input this diff against `011ccc19`.

Dispatch 4 returned approved, all prior findings resolved. The answer is now a permission that only a change to something the question named, or an explicit stop, can end; readiness is rechecked and never re-asked.

Dispatch 5: fresh state-model review of the approved revision, input the commit that lands it.

Dispatch 5 returned approved, all prior findings resolved; the review step is ticked.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 5 initial | Model, trace, carry-on, planner and drain results | Review aliases with callers | Inspect unchanged fixture traces |
| Installed trial (unknown) | 2 passes per inventoried path | Before change and fresh session after | Reuse samples by layout | Map relationship edges |
| Pressure (under 3 min 23 s for five dry runs) | 19 initial | Nine blind/new pairs plus old incident arm | Freeze the actual installed inputs | Grade finished rows |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare rollout notes |

## Outcome

### Landed 2026-12-27

Carrying on, planning and draining all look at waiting handoffs, active work and the saved line before choosing anything, and settle competing work in one question. The shared check is `concepts/bc-handoff/body/work-entry.md`. An order chosen at the start is not asked again. In projects with a work index the three skills need the current `bc-setup-project` pack and choose no work without it.

Two small misses were accepted after trials: on a request that only says to plan, the planner may read the drafts before it asks about the order; and a drain that uses only a tracker skips the list of waiting handoffs. Nothing here runs the line; that is `385-agents-run-the-line`.

### Trace installed entry paths

Fresh loader probes exposed three places to check before choosing work: the effective root instructions before rank, `bc-draft-to-ready/SKILL.md` before “Choose the mode first”, and `bc-ready-to-done/SKILL.md` before “Choose the source”. The drain can report an empty queue before its handoff preflight. Claude Code read the root through a `CLAUDE.md` symlink to `AGENTS.md`. Generated roots point to the split rules; setup preserved an existing root verbatim and an override displaced the root. Review and update the instructions actually loaded, then retry in a fresh session. Legacy `1-planned` needs `--migrate-work-layout`; missing indexed role rules need `--repair-work-layout`. Neither runs during discovery.

Pi expanded canonical `/skill:` names, not aliases made by linking the same body. The distributed `bc-plan-to-pipeline` and `bc-pipeline-to-done` stubs expanded with arguments intact; keep their loads to the canonical planner and drain. A catalog entry alone does not prove command handling. Use the canonical command or report missing support where an alias fails. A missing continuation runner prevents execution, not discovery.

**Decision:** put the read-only route in `bc-handoff/body/work-entry.md`. Extend the required `loads` edges `bc-draft-to-ready → bc-handoff` and `bc-ready-to-done → bc-handoff`. Both packs already include it, neither includes `bc-setup-project` (see `docs/guides/install-packs.md`). Declare `bc-setup-project → bc-handoff` and `bc-continue-work-sequence → bc-handoff` when directing those callers there. Keep the reader and role contract separate from a load. Loading continuation from either pack instead would cycle through its required planner and drain loads.

Use `python3 <bc-handoff>/handoff_store.py list` and inspect the main checkout’s legacy `.handoffs/` separately. Listing from a simulated linked checkout left both stores and Git excludes unchanged but omitted the legacy entry. `resolve` can migrate and attended `prune` deletes. With only a single skill or a stale companion, list locally without moving anything. Allow ordinary rank only when independently verified safe; otherwise name the missing pack or reader and stop affected selection.

**Reader trap:** on the same three-item sample, v0.13.0 returned zero items with `--json --no-history work` and three with `--json work`. It took `--no-history` as the directory. Judge each reader on disposable samples: compare returned paths with the actual mapped files, including an empty control, and require a bare candidate sequence whose revision matches the input SHA-256. The custom reader passed with the saved line, no line, no items and candidate input. The pre-JSON reader failed. Treat only failed or unprobed modes as unsupported. A missing `sequence` key is not null: require authoritative disk and tip absence for old unmarked rank-only use. These were loader and reader probes, not model trials.
