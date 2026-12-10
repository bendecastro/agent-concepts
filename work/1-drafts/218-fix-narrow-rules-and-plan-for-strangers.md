# Fix rules shaped by this repository, and stop new ones at planning

Why: the skills are for strangers in any kind of project, but the 0.14.0 and 0.15.0 items were planned from this repository's own friction (one writer, a slow gate, npm soak, the owner's machines and inbox). The 2026-12-10 narrowness audit found seven rules that waste time, stall or add noise elsewhere. Nothing at planning, review or testing asked who else runs a rule, so they passed every check.
Done when: the seven audit findings below are fixed with their tests; every work item that changes a concept body carries a `Who else runs this:` line naming two project kinds unlike this repository and what the rule does in each, the planning skill asks for it and lint warns when it is missing; a reviewer of a concept-body change flags narrow rules; and an away fixture must differ from the home one in its slow step or wait.
Stage: next
Blocked by: nothing
Kind: bug
Source: owner, 2026-12-10 ("how is it possible that you don't understand what this project is about?"); narrowness audit
Planned: owner answers 2026-12-10 (1a: one item, same batch as 217; 2a: promote 0.15.0 meanwhile)
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Design: [narrowness audit](../../docs/research/2026-12-10-narrowness-audit-0.14-0.15.md)
Who else runs this: a team web app where others push to main all day; a docs or research project with no qmd, no heavy jobs and no inbox.

## Notes

- Build in the same batch as `217-structure-work-around-time-sinks` (one gate, one release). 217 owns the time-sink concept, the Schedule loosening and the rigid-default review check; this item owns the narrow findings and the planning guard. Coordinate the `bc-code-review` check so there is one sentence covering narrow and rigid, not two.
- Audit findings are numbered as in the audit's first table.

## Steps

- [ ] **Team repositories in `bc-pipeline-to-done` (findings 1, 2).** A moved remote tip or a rejected batch push: replay the unpushed local landings onto the new tip and continue when every reviewed diff applies unchanged (the batch gate runs on the replayed tree); stop only on a conflict or changed diff. Closeout integration review ignores regenerated files (the work index) and the items' own files. Pressure tests: a team repo whose tip advances mid-run; a four-item batch whose only overlap is the index (expect no extra reviews).
- [ ] **Optional tools stay optional (findings 3, 4, 5).** `bc-safe-runs` memory budget applies only when heavy jobs (builds, browser tests) will run on this host; otherwise one line "no local heavy jobs". `bc-dispatching-parallel-agents` without `bc-safe-runs`: check memory itself and run at most one heavy job at a time, instead of deferring forever. `bc-setup-project` step 9: without qmd and without a collections file, skip in one line; use the per-host rollout only when more than one host is intended. Pressure tests: docs-only fan-out and remote children; dispatch with `bc-safe-runs` hidden; setup without qmd (expect no qmd text).
- [ ] **Conditional wording (findings 6, 7).** Branch rules: report GitHub's 403 message and call it a plan limit only when it says so, otherwise missing admin rights. Kernel: "When an inbox is configured, check it before reporting work complete". Reading checks (one conditional sentence each).
- [ ] **Stop it at planning.** `bc-plan-to-pipeline` (and the scaffolded work-item template) asks for `Who else runs this:` on items that change a concept body or other public instructions; `scripts/lint.py` warns when an item under `work/1-ready` or `work/2-active` touching concept bodies lacks it; `AGENTS.md` Test operation: the away fixture differs from home in its slow step or wait, and is graded on outcome. Pressure test: plan an item from a home-repo incident; blind vs with rule, graded on whether the plan names a different project kind and changes the rule for it.

## Outcome

<Filled when the item is finished or dropped.>
