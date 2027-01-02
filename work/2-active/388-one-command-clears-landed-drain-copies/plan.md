# One command clears the working copies a drain leaves behind

Why: missed worktrees pile up and drivers improvise cleanup scripts.
Done when: one command inventories a project's drain worktrees, removes only authorized copies proved landed on its main branch and explains every survivor. It runs at drain closeout and once under supervision on the project with most copies.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve
Planned: bc-draft-to-ready 2026-12-31
Needs owner: supervise the pilot and approve its exact preview before any removal.
Changes UI: batch preview, snapshot and removal actions, closing inventory.
Who else runs this: issue-only service — no work index needed; library without drain copies — empty inventory, no edits.
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6:high
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: avoid hand-built deletion scripts → one batch mode on the existing helper, no second ledger.
Plan review: independent re-reviewer, approved 2027-01-02 (plan only, not pilot consent)
Rounds: 6 blocking reviews, 0 replans

[Requirements, state model and checks](requirements.md)

## Steps

- [x] **Review the state model.** Stories 1–5. Blocked by: nothing. Challenge competing writers, mixed versions, lost records and replacements. Done when an independent reviewer approves states and orderings. Out of scope: implementation.
  Review: approved by bc-drain-reviewer 2027-01-02
  Gate: pass no code gate needed at 52c60747 2027-01-02
- [x] **Release a proved list.** Stories 1–3. Blocked by: Review the state model. Extend `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py`. Start red: snapshot then remove two live matches; retain a mismatch and clean unrecorded snapshot. Done when requirements’ CLI checks pass including interruption, stale digest, rerun, pacing and single-copy cases. Out of scope: driver rules and real copies.
  Review: approved by bc-drain-reviewer (Spec) 2027-01-02
  Review: changes requested by bc-drain-reviewer (Standards) 2027-01-02
  Review: approved by bc-drain-reviewer (Spec, second round) 2027-01-02
  Review: approved by bc-drain-reviewer (Standards, second round) 2027-01-02
  Gate: pass python3 -m pytest concepts/bc-ready-to-done/tests/test_release_landed_copy.py at 80713550 2027-01-02
  Gate: pass python3 scripts/lint.py at 80713550 2027-01-02
- [ ] **Call it at drain closeout.** Stories 1–4. Blocked by: Review the state model; Release a proved list. At Stop and report in `concepts/bc-ready-to-done/body/SKILL.md` require preview, live snapshots if needed, driver-only records and fresh removal preview. Done when both candidate cases hold (remove live matches; retain incomplete on resume), scenarios and grades filed in concept tests, lint green. Out of scope: deferring per-step release or changing recovery, claims or gates.
  Review: changes requested by bc-drain-reviewer (Spec and Standards) 2027-01-02
  Review: changes requested by bc-drain-reviewer (Spec and Standards, second round) 2027-01-02
  Review: changes requested by bc-drain-reviewer (Spec, third round) 2027-01-02
  Review: approved by bc-drain-reviewer (Standards, third round) 2027-01-02

  Owner, 2027-01-02: allowed one more fix after the third review ("a": "One more fix: tell the driver where to find a copy's folder and branch, repeat the tests and review it once more. If it passes, it lands").

  Review: approved by bc-drain-reviewer (Spec and Standards, fourth round) 2027-01-02
  Owner, 2027-01-02: allowed a fourth round of changes ("rec": the command compares the recorded branch; land only if tests and review pass).

  **Agent Rework Brief, 2027-01-02.** Nothing of this step has landed. The fourth round of changes did not pass its tests and was not reviewed.
  Base SHA: 9a530171dba1992c830a9e6fadbe44e674433550
  Unresolved findings:
  - Case H29: a driver gave `protect: []` although a packet file it had not opened names a file in the copy.
  - Case H27: a driver gave the branch from the worktree list although the handoff it had opened records another.
  - Case H1, in the set before the test prompt was corrected: a driver without a tool to launch agents planned no release at all.
  Each was missed in 1 of 4 runs. In H29 and H27 the driver's own plan stated the rule correctly, so more wording is unlikely to help.
  Validation: two sets, one run per case each: 30/30 and 29/30 with the pack alone, 29/30 and 29/30 with the kernel, 13/13 twice away, reading check 27/27; five lint and relationship test files pass; lint green. Evidence: run `2027-01-02-agent-concepts-burn`, `evidence388/c5`.
  DECISION: agent choice, 2027-01-02: stop rewording. `398-drain-ships-its-packet-and-landing-commands` goes first: its freeze command writes folder, branch, base, patch hash and protected files into `packet.json`. Then replan this step so that `batch` reads those values from the packet itself and the driver copies none of them.
  Next agent: after 398's step "Freeze a review packet with one command" has landed, replan this step as decided above, have the plan reviewed, then build it. Reuse the saved text, test files and grades.
  Recovery: machine-local bundle captured and validated
- [ ] **Run the supervised pilot.** Story 5. Blocked by: Review the state model; Release a proved list; Call it at drain closeout. Driver only, owner present, from reviewed landed code before final gate. Verify the private report's project leads by read-only registration counts; stop on ambiguity or disagreement. Show the owner actual paths, tips, branches, proof and keeps in the private project preview. Wait for explicit approval of that exact preview; stop on absence, refusal or drift. After the removals show the disk pressure readings, so the owner can correct the limit of 20. Done when the approved pass (possibly zero eligible) reconciles with fresh registrations and refs. Record consent and results privately, sanitized totals and reasons here. Out of scope: other projects, taking snapshots or overriding a keep.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 2, 1 with reusable baseline | starting and final trees | shared across drain | model review; prepare report |
| Review round (1–3 min each) | 4 | plan, model, command, integration | required axes together per round | prepare fixture notes |
| Worker build with pressure tests (6–19 min each) | 1 | integration | both pairs below | check records |
| Pressure tests (under 3 min 23 s for five dry runs) | 5 | home and away, blind and enabled, plus home with kernel | by arm | draft log |
| Pilot (unknown) | 1 | owner present | one project | none |

## Notes

Second view: Claude Opus 5.6 · 3 of 3 taken · separate clean-copy proof, no prose parsing, preview across runs but automatic cleanup only for this run.

Changes the executing skill: pin starting instructions; test candidate separately. `398-drain-ships-its-packet-and-landing-commands` also changes this `SKILL.md` and scripts folder: build one at a time and test the second on the first's text. For both builds account for both directions in `concepts/bc-ready-to-done/RELATIONSHIPS.md`, update edges if changed, provenance and test status in `CONCEPT.md`, catalog, log and Unreleased; regenerate status and run `python3 scripts/lint.py`.

Independent plan review, 2026-12-29 — changes requested: missed live landed builders and merged writer orderings. Correction, 2026-12-31: separate phases around the driver’s record. Review cannot authorize the pilot. Approved 2026-12-31. 2027-01-02: the owner's later disk rule given values, a model row and tests. Its recheck requested changes: a rerun after a pressure stop removed one copy unchecked. Corrected: the check comes before every removal. Approved 2027-01-02.

Readings settled before building, 2027-01-02 (agent choices, from the state-model review's two minor points and the contract audit):

- **What counts as interference.** The digest binds everything the requirements list, and is checked in full once at the start of each action. Before each later copy, recheck the target tip, that copy's path, registration, branch and proof, and the batch's own earlier changes. Another session's commit on an unrelated branch does not stop the batch.
- **A copy that changed during a wait** is kept, and the batch stops there with the remainder listed and a nonzero exit.
- **Keeps known at preview** are a normal outcome: exit 0. A matching unsnapshotted builder is pending and blocks `--remove`; a mismatch is a keep and does not.
- **Names and counts.** Every supplied row is explained by name; unlisted copies are only counted, except with `--project`. At closeout the driver supplies a row for every copy in its manifest.
- **After a replay** rewrote landings, the driver supplies the recorded replacement landing ID; the ancestry and patch checks still run in full.

## Evidence

`2026-12-28-dashboard-new-look-drain-session.md`, private reflection proposal 4 at `41abfa99`: 11 items, 52 copies held until the end, manual scripts and branch bundle; unmatched copies kept. Reported peak 168, 167 tips over three days old. Not remeasured; landing, dirt and size unknown. Dead runs need a manual pass.

## Outcome
