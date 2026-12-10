# Durable subagents: keep the core hard, loosen what rides along

Why: `bc-durable-subagents` protects against losing work, and its core is right, but three rules reach further than that purpose: a finished result must be integrated "before any other dispatch" (which blocks sending a reviewer first), the closing inventory lists every worktree in the repository including other people's, and gate and review must overlap even when they are not independent.
Done when: a finished result is secured at once (patch or commit recorded and verified) while landing may wait for review; the closing inventory covers this run's worktrees and branches and only mentions others; gate and review overlap is a default; manifest before dispatch, async fan-out, per-child artifacts and recover-before-relaunch are unchanged and still hold under their pressure tests.
Stage: next
Blocked by: 219-instruction-library-teaches-defaults-with-reasons
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group H; orchestration findings 1, 2, 8, 9
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a team controller that must have independent review before anything touches the integration tree; a shared repository where colleagues keep their own worktrees.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **Secure, then land.** `SKILL.md` Parent integration on receipt and `pi.md` Waiting: on receipt validate and record the result so it cannot be lost; integrate before dispatching work that builds on it; a review of that result may be dispatched first.
- [ ] **Closing inventory.** This run's manifest-recorded worktrees and branches are disposed of under the proof rules; others are left alone and at most counted.
- [ ] **Gate and review overlap** (`integrated-tree-gate.md`): default, with the reason; sequential when one depends on the other.
- [ ] **Keep.** "Two or more children means async": recorded total loss, and other harnesses may already use an equivalent. Add no exception.
- [ ] **Tests.** Rerun the existing durability scenarios; add a judgment fixture (team requires review before integration) and confirm the ordinary fixture still integrates on receipt.

## Outcome

<Filled when the item is finished or dropped.>
