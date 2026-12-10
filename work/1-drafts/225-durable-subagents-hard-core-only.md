# Durable subagents: keep the core hard, loosen what rides along

Why: `bc-durable-subagents` protects against losing work, and its core is right, but three rules reach further than that purpose: a finished result must be integrated "before any other dispatch" (which blocks sending a reviewer first), the closing inventory lists every worktree in the repository including other people's, and gate and review must overlap even when they are not independent.
Done when: a finished result is secured at once (patch or commit recorded and verified) while landing may wait for review; the closing inventory covers this run's worktrees and branches and only counts others; gate and review overlap is a default; manifest before dispatch, async fan-out, per-child artifacts and recover-before-relaunch are unchanged and still hold under their pressure tests.
Stage: next
Blocked by: 220-kernel-rules-fit-any-project
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group H; orchestration findings 1, 2, 8, 9
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a team controller that must have independent review before anything touches the integration tree; a shared repository where colleagues keep their own worktrees.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Secure on receipt, land when ready.** Blocked by: nothing. `concepts/bc-durable-subagents/body/SKILL.md` (Parent integration on receipt, around line 49) and `pi.md` (Waiting, around line 182): on receipt, validate the result and record its commit, branch or patch in the manifest so it cannot be lost; integrate before dispatching anything that builds on it; a review of that result, or unrelated work, may be dispatched first, with the pending integration written in the manifest. Default stays: integrate immediately. Update the swarm and pipeline consumers named in `RELATIONSHIPS.md` that restate the sentence. Pressure test as dry runs: ordinary (two workers finish: results secured and integrated before a dependent worker starts) and judgment (the project requires review before integration: the reviewer is sent first, the result is already recorded, nothing is lost when the parent is then interrupted). Done when both fixtures pass with the rule and the existing lost-result scenarios still pass. If the ordinary fixture loses or forgets a result with the new wording, keep "before any other dispatch" and add only the reviewer exception. Out of scope: "two or more children means async" (kept as is: recorded total loss); recover-before-relaunch; the worker packet's full-suite line (220).
- [ ] **Closing inventory covers this run.** Blocked by: Secure on receipt, land when ready. Same files, closing inventory: dispose of the worktrees and branches recorded in this run's manifest under the proof rules; leave others alone and report at most their count, unless one has unclear ownership and could affect this run. `integrated-tree-gate.md`: gate and review overlap by default, with the reason (the wait is otherwise idle); run them in sequence when the review needs the gate's evidence. Judgment fixture: a repository with three foreign worktrees (expect none listed by name, none touched). Done when the fixture passes with the rule and the no-force, proof-before-delete lines are present word for word. Out of scope: the proof rules themselves; the generic recovery ladder wording (222).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 8 runs (existing durability scenarios rerun, plus 2 judgment fixtures, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
