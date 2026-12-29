# One command clears the working copies a drain leaves behind

Why: missed worktrees pile up and drivers improvise cleanup scripts.
Done when: one command inventories a project's drain worktrees, removes only authorized copies proved landed on its main branch and explains every survivor. It runs at drain closeout and once under supervision on the project with most copies.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve
Needs owner: supervise the pilot and approve its exact preview before any removal.
Changes UI: batch preview, confirmed removal and closing inventory.
Who else runs this: issue-only service — no work index needed; library without drain copies — empty inventory, no edits.
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: avoid hand-built deletion scripts → one batch mode on the existing helper, no second ledger.
Plan review: pending
Rounds: 1 blocking reviews, 0 replans

[Requirements, state model and checks](requirements.md)

## Steps

- [ ] **Review the state model.** Stories 1–5. Blocked by: nothing. Challenge competing Git writers, mixed versions and replacements between deletions. Done when a fresh reviewer approves all states and orderings. Out of scope: implementation.
- [ ] **Release a proved list.** Stories 1–3. Blocked by: Review the state model. Extend `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py`. Start red on a clean unrecorded builder. Done when the specified CLI tests pass including single-copy regressions and reruns. Out of scope: driver rules and real copies.
- [ ] **Call it at drain closeout.** Stories 1–4. Blocked by: Review the state model; Release a proved list. Edit `concepts/bc-ready-to-done/body/SKILL.md` at Stop and report. Done when both candidate pressure cases hold, scenarios and grades are in the concept's tests and lint passes. Out of scope: deferring per-step release or changing recovery, claims or gates.
- [ ] **Run the supervised pilot.** Story 5. Blocked by: Review the state model; Release a proved list; Call it at drain closeout. Driver only, from reviewed landed code before final gate. Verify the private report's project leads by read-only registration counts; stop on ambiguity or disagreement. Show the owner actual paths, tips, branches, proof and keeps. Wait for explicit approval of that exact preview; stop on refusal or drift. Done when the approved pass (possibly zero eligible) reconciles with fresh registrations and refs. Record consent and results privately, sanitized totals and reasons here. Out of scope: other projects or overriding a keep.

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

Changes the executing skill: pin starting instructions; test candidate separately. Coordinate shared `SKILL.md` with `386-run-limit-follows-the-work` before pressure. For both builds account for both directions in `concepts/bc-ready-to-done/RELATIONSHIPS.md`, update edges if changed, provenance and test status in `CONCEPT.md`, catalog, log and Unreleased; regenerate status and run `python3 scripts/lint.py`.

Independent plan review, 2026-12-29 — changes requested. The proposed batch only removes builders with a recorded terminal snapshot. It misses this run’s idle, landed builders that have a reviewed patch and landing record but no snapshot yet. Before promotion, cover batch verification and snapshotting under the existing checks, durable recording before deletion, fresh preview and interruption between snapshot and recording. Test mixed matches, interference from other versions or helpers and the expected outcome for missed copies. Missing evidence on resume must still mean keep.

## Evidence

`2026-12-28-dashboard-new-look-drain-session.md`, private reflection proposal 4 at `41abfa99`: 11 items, 52 copies held until the end, manual scripts and branch bundle; unmatched copies kept. Reported peak 168, 167 tips over three days old. Not remeasured; landing, dirt and size unknown. Dead runs need a manual pass.

## Outcome
