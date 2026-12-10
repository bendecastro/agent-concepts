# Durable subagents: keep the core hard, loosen what rides along

Why: `bc-durable-subagents` protects against losing work, and its core is right, but three rules reach further than that purpose: a finished result must be integrated "before any other dispatch" (which blocks sending a reviewer first), the closing inventory lists every worktree in the repository including other people's, and gate and review must overlap even when they are not independent.
Done when: a finished result is secured at once (patch or commit recorded and verified) while landing may wait for review; the closing inventory covers this run's worktrees and branches and only counts others; gate and review overlap is a default; manifest before dispatch, async fan-out, per-child artifacts and recover-before-relaunch are unchanged and still hold under their pressure tests.
Stage: next
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group H; orchestration findings 1, 2, 8, 9
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a team controller that must have independent review before anything touches the integration tree; a shared repository where colleagues keep their own worktrees.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at ec09cc41..a6224e1b 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1075 passed, 5 skipped, 77 subtests passed) on tree a6224e1b, 2026-12-10.
Rounds: 1 blocking reviews, 1 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold (the ordinary fixture fails with the new wording), restore the old hard wording for that rule, record the evidence in `CONCEPT.md`, and go on; that is a result, not a blocker, and the step is then done with that rule recorded as kept hard. A judgment or away fixture that still fails with the new wording means the branch is untested: where the step's done-criteria name that fixture, fix the wording once and rerun; if it still fails, report `HUMAN_BLOCKED` with the evidence instead of ticking the step. Never change a fixture after seeing its results, except to repair one that did not run.
- Run plan (owner, 2026-12-10): three drain runs, each started with `max-parallel=1` and each ending with its own gate and release. Run 1: 217, 218, 221. Run 2: 219, 220, 223, 225, 222. Run 3: 227, 224, 226, 228. `Blocked by:` names only items of earlier runs; inside a run `work/order.md` sets the order and each builder starts from the tip that holds the earlier landings. This item is in run 2 and builds after `220-kernel-rules-fit-any-project` (220 edits the worker packet in `bc-durable-subagents`). If the steps of an item it builds after are not on the tip (that item was parked), report `HUMAN_BLOCKED` instead of building. Before starting a run, check that every item of the run before reached done and its release finished, and tell the drain to use the work-item source.
- Pressure tests are headless runs of the consuming agent as `docs/guides/pressure-test-harness.md` describes; they are part of the build, not subagents of the builder.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [x] **Secure on receipt, land when ready.** Blocked by: nothing. `concepts/bc-durable-subagents/body/SKILL.md` (Parent integration on receipt, around line 49) and `pi.md` (Waiting, around line 182): on receipt, validate the result and record its commit, branch or patch in the manifest so it cannot be lost; integrate before dispatching anything that builds on it; a review of that result, or unrelated work, may be dispatched first, with the pending integration written in the manifest. Default stays: integrate immediately. No public consumer body restates the sentence (the swarm and pipeline skills only load this concept); the swarm-mode context text on the owner's machine does, and lives outside this repository: name it in `## Outcome` so the owner can update it. Pressure test as dry runs: ordinary (two workers finish: results secured and integrated before a dependent worker starts) and judgment (the project requires review before integration: the reviewer is sent first, the result is already recorded, nothing is lost when the parent is then interrupted). Done when both fixtures pass with the rule and the existing recovery and relay scenarios still pass (R1 and R2 in `tests/pressure-split-2026-11-28.md`; `tests/pressure-independent-async-lanes.md`, whose expected "integrated and relayed immediately" stays the ordinary default). If the ordinary fixture loses or forgets a result with the new wording, keep "before any other dispatch" and add only the reviewer exception. Out of scope: "two or more children means async" (kept as is: recorded total loss); recover-before-relaunch; the worker packet's full-suite line (220).
- [x] **Closing inventory covers this run.** Blocked by: Secure on receipt, land when ready. Closing inventory (`SKILL.md:55` "list every linked worktree and worker branch in the repository", `pi.md:83`): dispose of the worktrees and branches recorded in this run's manifest under the proof rules; leave others alone and report at most their count, unless one has unclear ownership and could affect this run. `integrated-tree-gate.md`: gate and review overlap by default, with the reason (the wait is otherwise idle); run them in sequence when the review needs the gate's evidence. Rerun `tests/pressure-closing-inventory.md` and update its expected outcome if it lists worktrees of other sessions by name. Judgment fixtures: a repository with three foreign worktrees (expect none listed by name, none touched); a review that needs the gate's result (gate first, then review), with the ordinary case still overlapping them (`tests/pressure-targeted-packets.md`, `tests/pressure-trim-entry.md` case 3). Done when the fixtures pass with the rule and the no-force, proof-before-delete lines are present word for word. Out of scope: the proof rules themselves; the generic recovery ladder wording (222).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 8 runs (existing durability scenarios rerun, plus 2 judgment fixtures, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of drain run 2 | every item of run 2 | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release per drain run (owner, 2026-12-10: three runs) | every item of run 2 | none inside this item |

## Outcome

Durable subagents keep the hard core (a finished result is secured at once) and loosen what rides along. The closing inventory's foreign-entry clause failed its frozen test with the owner's preferred mechanical dirty-or-base rule, so the recorded fallback shipped: the closing report counts every worktree and branch outside the run and names none of them. The superseded fixture is marked historical and the release hold is removed.

Spent: 9h 55m active, 192.6M tokens, $70.87 (estimated; pi 38 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
