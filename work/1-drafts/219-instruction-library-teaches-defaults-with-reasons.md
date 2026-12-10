# Teach defaults with reasons in the instruction-writing skill

Why: `bc-prompting-agents` is the library every skill copies rule wording from, and its reusable blocks are rigid with no reason and no way out ("decide ALL files", "After any write/update", "never make single-step plans", "never end a turn with only a plan"). New rules inherit that shape. The owner wants skills that nudge capable models rather than constrict them.
Done when: the skill teaches one house shape for a rule (purpose, default, when to deviate (the agent names the concrete cost of following the default and says so in one line)), names the two kinds of rule that stay hard (irreversible harm; rules agents talk themselves out of) and says hard wording elsewhere needs a recorded weak-model failure; its own blocks follow that shape; the repository's `AGENTS.md` says the same in Spirit or Conventions, and lets a private overlay hold the owner's stricter choice among a skill's defaults.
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

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **House shape.** Add a short section to `bc-prompting-agents`: a rule states purpose, default, when to deviate (the agent names the concrete cost of following the default and says so in one line). Hard wording is for irreversible harm and for rules agents rationalise away; elsewhere it needs a recorded weak-model failure on an ordinary fixture, noted so it can be loosened later. Coordinate the wording with `217-structure-work-around-time-sinks` (its defaults-with-reasons sentence and review check) so there is one statement, not two.
- [ ] **Rewrite the rigid blocks** (`SKILL.md` around lines 198 to 214): batch independent reads when known, summarise at a checkpoint, deliver working output for an execution request and stop at a plan when the plan is what was asked or an approval blocks execution.
- [ ] **Overlay contract (owner decision 1a).** In `AGENTS.md` Conventions, "Private skill overlays": an overlay may also state the owner's stricter choice among a skill's stated defaults (for example "always HTML"); it still adds no new rules. Check the overlay line in skill bodies still reads true.
- [ ] **Test.** Pressure test on the stranger model, blind and with the skill: write three rules from incident descriptions (one harmless format rule, one count, one destructive-action rule); pass when the first two come out as defaults with a way out and the third stays hard with its reason. Away fixture: instructions for a non-code project.

## Outcome

<Filled when the item is finished or dropped.>
