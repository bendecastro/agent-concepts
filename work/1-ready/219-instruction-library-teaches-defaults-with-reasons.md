# Teach defaults with reasons in the instruction-writing skill

Why: `bc-prompting-agents` is the library every skill copies rule wording from, and its reusable blocks are rigid with no reason and no way out ("decide ALL files", "After any write/update", "never make single-step plans", "never end a turn with only a plan"). New rules inherit that shape. The owner wants skills that nudge capable models rather than constrict them.
Done when: the skill teaches one house shape for a rule (purpose, default, when to deviate (the agent names the concrete cost of following the default and says so in one line)), names the two kinds of rule that stay hard (irreversible harm; rules agents talk themselves out of) and says hard wording elsewhere needs a recorded weak-model failure; its own blocks follow that shape; the repository's `AGENTS.md` says the same, and lets a private overlay hold the owner's stricter choice among a skill's defaults.
Stage: now
Blocked by: 217-structure-work-around-time-sinks
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group A; discipline findings 8 and 12
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a team web app whose agents are asked for a migration plan (a plan is the deliverable; "never end a turn with only a plan" is wrong there); a research project where reading one file at a time is right and "decide ALL files first" wastes context.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **House shape.** Blocked by: nothing. Add a short section to `concepts/bc-prompting-agents/body/SKILL.md`: a rule states purpose, default, when to deviate (the agent names the concrete cost of following the default and says so in one line). Hard wording is for irreversible harm and for rules agents rationalise away; elsewhere it needs a recorded stranger-model failure on an ordinary fixture, noted so it can be loosened later. `217-structure-work-around-time-sinks` writes a defaults-with-reasons sentence in its new concept first: make this section the one full statement and reduce that sentence to a pointer here, so the rule has one home. Add two sentences to `AGENTS.md` Spirit naming the shape and the two hard kinds. Done when the section exists, the time-sink concept points to it instead of restating it, `AGENTS.md` names the shape, and lint passes. Out of scope: rewording rules in any other skill (items 220 to 228 do that); the `bc-code-review` check (owned by 217).
- [ ] **Rewrite the rigid blocks.** Blocked by: House shape. In the same file (around lines 198 to 214): batch independent reads when they are already known; summarise at a checkpoint, after a batch or when context loss would cost; deliver working output for an execution request and stop at a plan when the plan is what was asked or an approval blocks execution; a one-step plan is fine for one-step work. Done when none of the four quoted phrases remains as an unconditional rule and each block states its reason and its way out. Out of scope: blocks about irreversible actions, verification before completion and review independence: unchanged.
- [ ] **Overlay contract.** Blocked by: nothing. Owner decision 2026-12-10: public skills carry defaults; the owner's stricter choices live privately. In `AGENTS.md` Conventions, "Private skill overlays": an overlay may also state the owner's stricter choice among a skill's stated defaults (for example "always write the HTML report"); it still adds no rule the skill does not have, and every tool works without it. Check that the overlay line in skill bodies that have one still reads true, and reword it in those bodies only if it says overlays hold tool names only. Done when `AGENTS.md` states the widened contract with its reason and no skill body contradicts it. Out of scope: writing any private overlay or preference file (the owner's machine, not this repository); adding the overlay line to skills that lack it.
- [ ] **Pressure test.** Blocked by: House shape, Rewrite the rigid blocks. Stranger model, blind and with the skill. Ordinary fixture: write three rules from incident descriptions for a code project (a report format, a count, a destructive action); pass when the first two come out as defaults with reason and way out and the third stays hard with its reason. Away fixture: the same for a non-code project (a research notes vault: a citation format, a source count, deleting raw sources). Store scenarios and results in `concepts/bc-prompting-agents/tests/`. Done when results are recorded; with the skill both fixtures pass; if the blind arm already passes, say so and record it. Out of scope: testing the skills that copy from this library.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 4 runs (2 fixtures, blind and with skill) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
