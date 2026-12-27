# Follow the confirmed line in order and stop where it ends

Why: Discovering a line is not enough if the owner must launch each command again, builds race ahead or an interrupted action runs twice.
Done when: A fresh installed run uses one entry answer, follows exact named work, demonstrates real owner-equivalent command dispatch and stops at the first break or saved end. Recovery never guesses an effect.
Stage: now
Blocked by: 382-breaks-never-hide-work, 383-agents-ask-about-the-line, 384-one-machine-runs-the-line
Kind: feature
Source: bc-council-create-plan
Changes UI: The entry choice confirms exact command arguments; stops name what ran, what remains and how to continue.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: make saved order binding without a general launcher → one guarded handoff into existing skills and one checkpoint at a time
Plan review: approved 2026-12-27 by round-3-reviewer (pi · anthropic/claude-sonnet-5-6:medium), after the replan the owner chose; both earlier blocking findings closed, four small notes applied
Rounds: 2 blocking reviews, 1 replans
Who else runs this: a standalone package plans only its named drafts without dashboard receipts; an issue-only service with no line keeps its normal drain.

## Steps

- [ ] **Review the state model.** Blocked by: nothing. Stories 1–6. Have a fresh reviewer other than the planner challenge [the tables](requirements.md#state-model), including prior manual effects, receipt replay, stale pins and mid-delivery changes.
  Done when: the independent reviewer approves states, orderings, host/version pairings and stop outcomes.
  Out of scope: implementation or substituting plan review.

- [ ] **Find the guarded invocation path.** Blocked by: Review the state model. Stories 1–3. Run the [host trial](requirements.md#testing-decisions) with a harmless restricted skill then a constrained real council path and a one-item disposable delivery. Record resolution, tools, evidence and capability per intended host.
  Done when: each host has demonstrated guarded dispatch, a specific adapter to prove, or a named refusal. A checkpoint or dry run alone fails this test.
  Out of scope: changing global invocation flags, real owner work, privileged services or dashboard issuance.

- [ ] **Continue and recover one assignment.** Blocked by: Review the state model, Find the guarded invocation path. Stories 1, 3, 6. Connect the entry result to explicit continuation. Implement the transition and effect rules for tasks, breaks, investigations and source-bound actions. Keep unproved action paths blocked.
  Done when: installed-reader/helper tests show exactly one first pin or stop, old acknowledgment on edited future, bound consent and no replay after interrupted effects, uncertain checkpoints or divergence.
  Out of scope: arbitrary command execution, a new progress format or lease.

- [ ] **Dispatch only the confirmed command.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment. Stories 1–3. Implement the proved host route or narrowly scoped adapter, including target-skill guards. Prove exact entry confirmation first, then the independent receipt-verifier fixture.
  Done when: a constrained actual workflow runs once without repasting. Negative authority cases and unsupported hosts stop; the receipt fixture accepts only matching trusted evidence. No second ordering or launch prompt.
  Out of scope: receipt issuance, shell fallback, new hardware or relaxing command-specific interaction.

- [ ] **Plan only the ordered drafts.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment. Stories 3, 4. Apply exact batch membership, freezing, evidence and order checks to the helper and named planner through planner closeout.
  Done when: fixed and live runs retain exact order across rank changes and save valid advice. Missing or held members stop, and planning alone makes no build claim.
  Out of scope: survey edits, changing default rank or authoring a delivery.

- [ ] **Deliver without overtaking.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment, Plan only the ordered drafts. Stories 3–5. Apply named limits through selection, review, landing and original-run recovery. Test separate closeouts on real disposable targets.
  Done when: traces show serial claims and reviews, ordered landings, exact-tip evidence and accounting for every member, including unreached members after a stop. Unsafe groups and unknown effects cannot advance.
  Out of scope: changing ordinary drain parallelism, building upstream items or silently splitting an authored group.

- [ ] **Close out a shared gate.** Blocked by: Review the state model, Deliver without overtaking. Stories 3–5. Share final gate, closeout and permitted publication only for adjacent independent builds in one authorized delivery. Run the shared-gate rehearsal in [Requirements](requirements.md#testing-decisions).
  Done when: intervening rank and line commits reconcile without touching staging, the final gate checks the protected exact tip and required boundaries force separate deliveries.
  Out of scope: combining distinct deliveries or changing publication rights.

- [ ] **Rehearse the installed line.** Blocked by: Review the state model, Find the guarded invocation path, Dispatch only the confirmed command, Plan only the ordered drafts, Close out a shared gate. Stories 1–6. Run the combined rehearsal and paired pressure cases on disposable installs. If they pass, set `deployed: yes` and regenerate the public list and packs in the same change, as [Requirements](requirements.md) says; never install into the real home.
  Done when: actual artifacts show one scope question, one dispatch, first closeout before the hunt, no claim across the break or end and exclusive recovery. Publish only verified capabilities; missing real dispatch blocks execution readiness. Lint in the worktree shows no error; a missing-link warning is expected until the next step. If a case still fails, keep `deployed: no` and stop the item with `Replanning: <case> — decides: agent`.
  Out of scope: the real install, dashboard rollout, owner data repair, deployment by assumption or release.

- [ ] **Install and prove.** Blocked by: Review the state model, Rehearse the installed line. Stories 1–6. Driver-run, no builder, straight after the previous step lands and before the batch's final gate. From the permanent main checkout run `python3 scripts/deploy-local-skills.py`, then check the installed skill in fresh sessions of each supported host on disposable projects, then run `python3 scripts/lint.py`. Tick this step in its own commit before the final gate.
  Done when: the links resolve to the main checkout, each supported host finds the skill and refuses to start it without the owner, and lint reports no error and no missing-link warning. The batch's one full gate then runs on that exact tree. On a failed check, follow the rollback in [Requirements](requirements.md) before any gate.
  Out of scope: repeating the rehearsals, running a real project's line, or releasing.

## Notes

The planner and drain may be building themselves. Use disposable installed copies, freeze paired inputs, serialize shared helper/body edits and reread changes after landing. Keep script-driven pressure dry runs separate from live disposable proofs. No dependency on a dashboard issuer: the exact entry route must work alone.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 8 initial | Model and seven step results | Review consumers with producer | Inspect existing traces |
| Host trials (unknown) | 2 passes per intended host | Probe and candidate or refusal | Harmless skill, supported council and one-item delivery | Prepare negative cases |
| Pressure (under 3 min 23 s for five dry runs) | 21 initial | Ten blind/new pairs plus old incident arm | Freeze installed bodies per pair | Grade completed rows |
| Disposable real rehearsals (unknown) | 4 positive paths plus 6 stop variants | Break/return, flexible, end (step 8), shared gate (step 7); isolate refusal causes | Reuse checked fixtures, not prior approvals | Check independent evidence |
| Installed check (unknown) | 1 per supported host | Each host reads the links itself | All hosts after one install | Prepare closeout notes |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare support matrix |

## Replan notes

### 2026-12-27

- Trigger: two blocking plan reviews in a row, both on the real install of `bc-continue-work-sequence`. The first: an install run from a builder's temporary worktree leaves links that break when that worktree is removed. The second, after the correction: with `deployed: yes` landed and the install held until after the final gate, `scripts/lint.py` finds no link and the gate fails before the install may run; a failed installed check would leave `deployed: yes` without a link; and a tick after the gate is not an allowed closeout record.
- Outcome each must reach: links point only to the permanent main checkout; the final gate runs on a tree whose `deployed:` value matches the installed links; a failed installed check returns `deployed:` to `no` before the gate; nothing outside the allowed closeout records changes after the gate.
- Owner decision, 2026-12-27: keep the install here as its own last step, in the order that shipped 333-council-create-plan-skill: land, install from the main checkout, check in fresh sessions, final gate, closeout.
- Changed: the rehearsal step now ends with `deployed: yes` and no real install; a new last step installs and checks; its Schedule row and the packaging paragraph of `requirements.md` follow that order. The other steps stand.

## Outcome
