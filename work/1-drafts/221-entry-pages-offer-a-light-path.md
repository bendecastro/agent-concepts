# README and guides: a light path and honest limits

Why: The pages a stranger reads before installing present the full scaffold, plan and pipeline loop as the way in, state rules more strictly than the skills do ("Every change starts with a failing test", fresh review for every change, guardrails "run on every change"), and hide limits a team must know (the pipeline lands on trunk and opens no pull requests). Manual-harness users are given contributor duties.
Done when: the README opens with a path for small or one-off work (one skill, a normal session, no scaffold) with a docs or research example; the three overclaims match the skills; packs are described as bundles, not minimums; setup output is described per project kind; the pipeline guide states up front what it requires (Git, local-only or authorised target-branch landing, no PR-first delivery); `bootstrap.md` and `harnesses.md` separate consumer steps from contributor steps.
Stage: now
Blocked by: nothing
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group C; entry findings 1 to 8
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a person maintaining a small documentation site; a protected-branch team whose changes must enter through approved pull requests.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **Light path.** README: a short section above the workflow for small or non-code work; label the factory loop as the opt-in path for sustained queued work; session retrospective suggested after friction (and note it is Pi only).
- [ ] **Overclaims.** Reword the test-first, review and guardrail sentences in `README.md` and `docs/guides/workflows.md` to what the skills do.
- [ ] **Packs and setup.** `install-packs.md` and README: a pack is a bundle for a workflow; single skills work alone. `workflows.md`: list setup output per archetype (code, operations, learning, knowledge).
- [ ] **Pipeline limits.** `docs/guides/pipeline.md`: state requirements and the trunk-landing limit at the top; point PR-first teams at standalone planning and review. Coordinate with `218-fix-narrow-rules-and-plan-for-strangers` (team repositories).
- [ ] **Consumer versus contributor.** `bootstrap.md`, `harnesses.md`: consumer prompts carry no canon-editing or deploy-recording duties; those sit under a contributor heading.
- [ ] **Check.** Reading check by a fresh reviewer given only the pages and two personas (small docs site, PR-first team): can each tell in two minutes what to install and what does not apply. Run `bc-plain-language` and `bc-unslop` passes.

## Outcome

<Filled when the item is finished or dropped.>
