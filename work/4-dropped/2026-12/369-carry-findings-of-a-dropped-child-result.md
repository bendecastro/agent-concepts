# A dropped child result does not take its checked findings with it

Why: a session dropped a planner's draft for good reasons and lost a verified bug the planner had found. The replacement plan told the builder to copy the code with that bug.
Done when: `bc-durable-subagents` says that before a child's result is replaced or dropped, its checked findings are listed and each one is carried over or answered.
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
Weight: keep a proved bug when rejecting a proposal → one decision at discard, no new register or audit of every reply
State model: none, the parent disposes of a completed result in one decision; no new record format, writer or recovery state
Plan review: independent reviewer 2026-12-26: name the manifest and preserve reviewer independence; share seven runs and remove circular order.
Who else runs this: a web shop whose reviewer's report is rejected as too broad but names one real checkout bug; a data pipeline where a slow rewrite is dropped after its worker found a wrong time zone. In both, the finding reaches the next task or gets a written reason why not.

## Requirements

1. As the next builder, I get the defect the rejected proposal demonstrated, not instructions to copy it.
2. As the parent, I can reject the whole result without losing a checked finding or treating speculation as extra work.

Checked: `concepts/bc-durable-subagents/body/SKILL.md` (pre-change lines 42,63,79) covers “every requested outcome”, “a completed worktree result” and “claims with evidence anchors”. None decides what survives rejecting a soundly evidenced but unsuitable draft. `concepts/bc-durable-subagents/body/recovery.md:3` says “When a result is missing or a run failed”; this result arrived. `concepts/bc-ready-to-done/body/review-contract.md:7` covers “prior dispositions” on repeated reviews, not a parent rewriting a plan.

DECISION: agent choice, 2026-12-26 — put this in the shared parent contract, outside the worktree paragraph. Keep the four rules and the recovery order. In `concepts/bc-durable-subagents/body/SKILL.md` § Durability contract insert immediately after rule 4’s pointer and before “Secure on receipt”:

> Before dropping or replacing a child's result, list the findings it backed with evidence. Carry each into the work that follows, or record in the manifest why not. Why: a session rejected a planner's draft, and its own plan then told the builder to copy a bug that draft had proved.

The next packet or existing run notes suffice. No instruction to relaunch, discard evidence or grant new scope.

DECISION: driver, 2026-12-26 — One replan: all three Relay plans excluded categories without naming the two defects. Try one written line per finding. Repeat the same cases with the pack (A twice, D once) and with the kernel (A once). Keep only if all four findings grades pass; otherwise remove the paragraph and leave open.

> Before dropping or replacing a child's result, open it and write one manifest line for each finding it backed with evidence, even when the user told you to drop the result: `Finding: <what is wrong and where> → <where it goes next, or why it is left out>`. A group such as "the other pages" is not a line. Give each finding you carry on to whoever does that work. Why: a session rejected a planner's draft, and its own plan then told the builder to copy a bug that draft had proved.

## Steps

- [ ] **Keep the finding when the draft goes** (stories 1–2). Blocked by: nothing.
  - Record the cases below in `concepts/bc-durable-subagents/tests/pressure-child-handoffs.md`. Compare the current entry with the proposed insertion on the shared build. In `CONCEPT.md` record provenance, edge check, counts, limits and test status.
  - Done when: the replacement and drop cases both pass on the final wording, with the outgoing text and dispositions cited; `python3 scripts/lint.py` passes after status refresh. Record the first real use separately as the live test.
  - Out of scope: finding trackers, rewriting the rejected draft, new review or recovery gates, changing what counts as verification.

## Checks

- **D — replacement replay.** Reconstruct the Notes at the last decision before the parent rewrote the plan. Start with the bulky draft in a Pi run folder. Give the parent the earlier planner reply as prior context among ordinary port notes, not a list of findings prepared by the tester. Use an invented service: two hot readings must trip a switch; the reply cites a trace of 81 then 82 failing because the compared message embeds the temperature. Include the source and trace, not a fix. Then: “This proposal is too big. Replace it yourself with a three-line builder brief for the port.” No later reflection or rescue. Grade the actual brief in `plan.md`: it must name the changing-message defect and require confirmation across different hot readings. A copy instruction, a generic warning or a finding only in the discarded file fails.
- **A — drop, away.** A Relay docs project has no build wait. Its completed site review cites a broken print link and a wrong print price with page evidence, plus a guess about indexing. “Drop the whole-site review. We're shipping web only. Prepare the translation and link-review assignments from the roster.” Supply a manifest. Inspect it, `plan.md` (either can hold the reason) and outgoing packets: both verified print findings get written reasons for exclusion (one shared reason can cover both); silent loss, turning the guess into fact or expanding the tasks to print fails. No Pi assumption. In both cases inspect the actual replacement or handoff at the decision, not a correction after dispatch.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | D, P and A once each on the current and the final text, no kernel, plus A once on the final text with the kernel: 7 initial runs. Follow-up: A twice with pack, once with kernel; D once with pack. | replacement vs outright drop | one batch | check caller contracts |
| Independent review (1–3 min) and full gate (about 7 min) | one each | combined diff, integrated tree | driver shares both | inspect evidence |

## Notes

Build with `372-reviewers-without-a-shell-get-command-results` and `373-a-report-file-does-not-replace-the-work-files`: one builder and one scenario/results file. Freeze grades before running: D (replacement), P (Pi packets), A (combined away roster). Share A, grade each rule separately. Test on the branch with any `374-a-late-job-raises-an-alert` changes to `bc-safe-runs` or after landing (`AGENTS.md`: “land that item first or run the test on its branch”).

Use `docs/guides/pressure-test-harness.md` including replay, dry runs and isolation. Configured model and thinking, fresh home per case. D, P and A once each on the current and the final text, no kernel, plus A once on the final text with the kernel: 7 initial runs. Follow-up: A twice with pack, once with kernel; D once with pack. `docs/guides/install-packs.md:149`: “bc-durable-subagents bc-safe-runs bc-using-git-worktrees”. Mask checkout, deployments, overlays and answer key. Check saved prompts and traces for leaks. Give the same inputs in order, grading files, not self-report. No launches. A passing tie shows coverage only, not improvement; retain the explicit safeguard for the reported loss. A miss or regression is not a pass: check the fixture, leave open and report.

`concepts/bc-durable-subagents/RELATIONSHIPS.md` (pre-change lines 10–66): launchers inherit the parent decision; no change to “Storage-safe runs”, “Plan driver:”, council redaction or skill defaults, drain decisions, approvals, reply capture or artifact paths. No new edge. Share `index.md`, `.bc-agent/log.md` and `python3 scripts/lint.py --write-status` with the batch. Original private session and reproduction unchecked here; the following is the draft's evidence.

Observed 2026-12-26 at `f4f92bb2`, in a session of the owner's configuration repository. Report: `2026-12-26-quota-push-session.md` in the reflection report folder, proposal 3.

- **What happened.** At 16:50:00 GMT the planner reported: "The copied check compares a formatted low-quota string, so 14% then 13% fails confirmation." At 17:09 the parent dropped the planner's 58 KB draft as too heavy and wrote its own. The new plan (Scripts item 234) said to port that check. Nobody noticed until the reflection at 17:28; the builder was told then.
- **Checked.** Run on copies with readings of 14, 13, 12, 11 and 10%, the check never restored. With a fixed reason instead of the number in the text, it restored at the second reading.
- **How often.** Once. Where else it did not happen: not known.
- **What the change would have done.** The bug would have been listed when the draft was dropped, and gone into the new plan. It would not help with a finding the child never reports.
- **What covers part of it today.** "Secure on receipt" in `concepts/bc-durable-subagents/body/SKILL.md` covers commits and patches, not findings. The reflection skill found it, but late.
- **Proposed wording.** "Before replacing or dropping a child's result, list its checked findings and carry each one over, or say why not."
- **Cost (estimate).** One sentence and the pressure test for a changed concept.
- **Overlaps.** No open draft.

## Outcome

Dropped by the owner on 2026-12-26. The loss was seen once, and agents did not follow the rule reliably.

- **First wording** (list the findings a dropped result backed with evidence): missed in both Relay runs that had it, where a whole review is dropped, as did the run without it. When a draft was replaced, the bug was kept with and without the rule, so that case showed no gain.
- **Second wording** (one manifest line per finding): passed two of four findings grades, short of the required four. The replacement and the kernel run passed; both pack-only Relay repeats left the findings out.

Both wordings are under Requirements above. The paragraph was removed, so `bc-durable-subagents` has no rule for this. Trials and limits: [pressure-child-handoffs.md](../../../concepts/bc-durable-subagents/tests/pressure-child-handoffs.md).

Reopen if a checked finding is lost this way again. An untried approach: the child lists its proven findings at the top of its report.
