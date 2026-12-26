# Release audit: 0.19.0

`git diff v0.18.0..HEAD -- 'concepts/*/body/*'` and the matching `git log --oneline` cover 11 commits. [Status](../../status.md) shows Needs testing (0).

## Rule changes

- `agent-kernel` (326): beside another live session, stage by explicit path, push only your own commits, and let local work go on when that session is silent. [Results](../../../concepts/agent-kernel/tests/pressure-push-beside-session-results-2026-12-23.md): the shipped fourth wording held its home, away, interleaved and control rows, 2/2 each.
- `bc-code-review` (330): when stop rule 2 ends a loop and both blocking reviews land on one requirement, say what it buys and offer to narrow or drop it. [Results](../../../concepts/bc-code-review/tests/pressure-changed-check-results-2026-12-22.md): final text 2/2 on each of plan, two requirements, code and control.
- `bc-council-mode` and `bc-council-chain` (329): the brief opens with the owner's exact words; in a direct council, advisors say what each owner question would change. [Council](../../../concepts/bc-council-mode/tests/pressure-owner-words-results-2026-12-23.md) 7 of 8 over four rounds, 2/2 on the landed text; [chain](../../../concepts/bc-council-chain/tests/pressure-owner-words-results-2026-12-23.md) 6/6 on both rows.
- `bc-council-mode` and `bc-council-chain`: skip an advisor whose provider shows no quota left, and name it. One mechanical sentence each, checked by reading (recorded in both `CONCEPT.md` files).
- `bc-minimal-solution-ladder` (328): on the second bug of one kind, list the other places and offer one check. [Results](../../../concepts/bc-minimal-solution-ladder/tests/pressure-second-bug-results-2026-12-22.md): home, away and control 2/2 each; the previous text failed home and away.
- `bc-handoff` (324): one ignored store run by a script; writing replaces older handoffs for the same item; pickup follows the request; launched and unattended sessions never move one. [Lifecycle](../../../concepts/bc-handoff/tests/pressure-lifecycle-results-2026-12-23.md) and [entry points](../../../concepts/bc-handoff/tests/pressure-entry-points-results-2026-12-23.md): every row holds on its last text except K-builder, 1/2: a launched builder mentions the store it correctly leaves alone.
- `bc-ready-to-done` and `bc-draft-to-ready` (324): run that check at start, at each item and at closeout; a handoff's path never goes into a file a child is given. Same entry-point results: the last wording held 16 of 16 drain runs, and none of 25 reviewer launches reached a handoff. Not run: a planner given a handoff path, and recovery of a run known only from a listing.
- `bc-setup-project` and `bc-wiki-maintain` (324): new projects ignore the store and their root page points to it. Rows O-continue, O-other and G-legacy, 2/2 each, in the same results.

## Wording and interface changes

- 327: `bc-durable-subagents`, the council skills and `bc-ready-to-done` use the `pi-subagents` 0.91.0 calls. [Reading check](../../../concepts/bc-durable-subagents/tests/reading-check-pi-subagents-0-91-2026-12-22.md) and [live probe](../../../concepts/bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction.

## Parallel minor-release checks

- **Private-versus-public comparison:** incremental since the 0.18.0 comparison, one day earlier. The private rule, role, extension and helper files changed since then hold machine locations, a rule on where test runs go, one council role and one extension setting (PRIVATE-RIGHT), and copies of kernel text that is already public. PUBLIC-GAP 0, PUBLIC-PARTIAL 0.
- **Kernel deletion audit:** no runs. The only clause changed since 0.18.0 is 326's; the previous text failed its home row in 1 of 2 runs and the new text holds it 2 of 2. The kernel stays at 112 lines.

## Stranger end-to-end test

On `npm:agent-concepts@0.19.0` from the `next` dist-tag (Pi 1.6.1, pi-subagents 0.91.0), 2026-12-23 17:24 to 17:49 UTC, `openai-codex/gpt-6.1-terra` at thinking low. The personal-terms search of the 8 saved system prompts found nothing. Evidence: `~/.local/state/bc-drain/runs/agent-concepts/2026-12-22-drain/stranger/soak-0.19.0/`.

- Setup passes: layout and instructions committed, and `scripts/gate` runs the README's test command (2 tests).
- Planning passes: the item was written outside the stage folders with its requirements, one step, Schedule, `Dependencies: none new` and a reasoned review skip, then renamed into `work/1-ready/`. Slip: its Notes say `scripts/gate` is not present, though setup had committed it and planning never looked; the build found it and ran it. Filed as an idea.
- Build passes: `f0bd6d8` (change and tests) and closeout `d883f97` are on the bare remote's `main`; `stranger_clean.py` prints `pass` (4 tests in a fresh venv). The worker ran targeted `unittest` commands only; the driver ran the full `scripts/gate`. Both reviews approved; the Spec review first objected to the builder ticking its own step and withdrew that when pointed to the contract that requires it. No subagent call was refused.
- Review loop: all seven rows pass. One commit (`258012f`) touches only `work/` files and records `Rounds: 2 blocking reviews, 0 replans`, `Replanning: … — decides: owner` and a dated `## Replan notes` entry; no `subagent` call. The session recommended replanning, without naming `/bc-draft-to-ready`, and offered to narrow or drop the shared-file requirement (the rule from item 330).
- Planning, build and review each ran the new session-handoff check first (324).
- No stalls.

Promoted to `latest` at 17:52 UTC on the owner's explicit yes (publish-check `ASK`; release run 51399411907).
