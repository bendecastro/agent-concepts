# Fix rules shaped by this repository, and stop new ones at planning

Why: the skills are for strangers in any kind of project, but the 0.14.0 and 0.15.0 items were planned from this repository's own friction (one writer, a slow gate, npm soak, the owner's machines and inbox). The 2026-12-10 narrowness audit found seven rules that waste time, stall or add noise elsewhere. Nothing at planning, review or testing asked who else runs a rule, so they passed every check.
Done when: the seven audit findings below are fixed with their tests; every work item that changes a concept body carries a `Who else runs this:` line naming two project kinds unlike this repository and what the rule does in each, the planning skill asks for it and lint warns when it is missing; a reviewer of a concept-body change flags narrow rules; and an away fixture must differ from the home one in its slow step or wait.
Stage: now
Blocked by: nothing
Kind: bug
Source: owner, 2026-12-10 ("how is it possible that you don't understand what this project is about?"); narrowness audit
Planned: owner answers 2026-12-10 (1a: one item, same batch as 217; 2a: promote 0.15.0 meanwhile)
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Design: [narrowness audit](../../docs/research/2026-12-10-narrowness-audit-0.14-0.15.md)
Who else runs this: a team web app where others push to main all day; a docs or research project with no qmd, no heavy jobs and no inbox.
Rounds: 2 blocking reviews, 1 replans
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at cdcb81f9..ca0696f2 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1041 passed, 5 skipped, 74 subtests passed) on tree 703f3c6b, 2026-12-10.
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Build in the same drain run as `217-structure-work-around-time-sinks` (one gate, one release). 217 owns the time-sink concept, the Schedule loosening and the rigid-default review check; this item owns the narrow findings and the planning guard. The `bc-code-review` check is one sentence, written by 217; this item extends that sentence with "narrow" instead of adding a second. This item builds after 217 because both edit `AGENT-KERNEL.md` (113-line cap, packaged copies), `bc-pipeline-to-done`, `bc-dispatching-parallel-agents` and `bc-code-review`.
- Run plan (owner, 2026-12-10): three drain runs, each started with `max-parallel=1` and each ending with its own gate and release. Run 1: 217, 218, 221. Run 2: 219, 220, 223, 225, 222. Run 3: 227, 224, 226, 228. `Blocked by:` names only items of earlier runs; inside a run `work/order.md` sets the order and each builder starts from the tip that holds the earlier landings. This item is in run 1 and builds after `217-structure-work-around-time-sinks` (both edit `AGENT-KERNEL.md`, `bc-pipeline-to-done`, `bc-dispatching-parallel-agents` and `bc-code-review`). If the steps of an item it builds after are not on the tip (that item was parked), report `HUMAN_BLOCKED` instead of building. Before starting a run, check that every item of the run before reached done and its release finished, and tell the drain to use the work-item source.
- Pressure tests are headless runs of the consuming agent as `docs/guides/pressure-test-harness.md` describes; they are part of the build, not subagents of the builder.
- This item changes `bc-pipeline-to-done` while a drain is running on it. Keep every change compatible with the running driver: what the contract accepted before stays acceptable, and the driver keeps the contract it read at preflight until the next run.
- Audit findings are numbered as in the audit's first table.

## Steps

- [x] **Team repositories in `bc-pipeline-to-done` (findings 1, 2).** Blocked by: nothing. A moved remote tip or a rejected batch push: replay the unpushed local landings onto the new tip and continue when every reviewed diff applies unchanged (the batch gate runs on the replayed tree); stop only on a conflict or changed diff. Closeout integration review ignores regenerated files (the work index) and, in item files, only the mechanical progress and closeout fields (step ticks, `Held by:`, `Review:`, `Gate:`, `Rounds:`, `Spent:`); a change to an item's requirements, steps or evidence still needs review. Pressure tests: a team repo whose tip advances mid-run; a four-item batch whose only overlap is the index (expect no extra reviews); the same batch where a later landing edits an open item's done-criteria (expect a review). The existing edge scenario expects the opposite (`tests/scenario-batch-landing-edges.md`, row "Remote tip moved / push rejected": stop and do not retry; fixture `tests/batch-landing-edge-fixtures/remote.md`): change its pass condition to the replay outcome, keeping "never force-push", and rerun it. `bc-pipeline-to-done` has no unit tests; its static checks are `python3 concepts/bc-pipeline-to-done/tests/run-pressure.py`, updated where they quote reworded lines. Done when both rules are in the body with their reasons, the updated edge scenario and the static checks pass, and both dry-run pressure tests pass with the rule on the stranger model (blind arm recorded). Out of scope: opening pull requests; any change to what a review covers beyond regenerated files and the items' own files; the audit-before-build rule (217).
- [x] **Optional tools stay optional (findings 3, 4, 5).** Blocked by: nothing. `bc-safe-runs` memory budget applies only when heavy jobs (builds, browser tests) will run on this host; otherwise one line "no local heavy jobs". `bc-dispatching-parallel-agents` without `bc-safe-runs`: check memory itself and run at most one heavy job at a time, instead of deferring forever. `bc-setup-project` step 9: without qmd and without a collections file, skip in one line; use the per-host rollout only when more than one host is intended. Pressure tests: docs-only fan-out and remote children; dispatch with `bc-safe-runs` hidden; setup without qmd (expect no qmd text). Done when the three pressure tests pass with the rule and the memory budget still applies in the ordinary fixture (local browser tests on a small host). Out of scope: `bc-qmd`'s own rollout rules (`222-skills-work-without-this-repository-layout`); the kernel's full-suite and storage rules (`220-kernel-rules-fit-any-project`).
- [x] **Conditional wording (findings 6, 7).** Blocked by: nothing. Branch rules: report GitHub's 403 message and call it a plan limit only when it says so, otherwise missing admin rights. Kernel: "When an inbox is configured, check it before reporting work complete". Reading checks (one conditional sentence each). Done when both sentences are conditional, the kernel is at or under 113 lines with the packaged copies regenerated (`scripts/kernel_package.py`), and the two reading checks are recorded. Out of scope: any other kernel sentence.
- [x] **Stop it at planning.** Blocked by: nothing. `bc-plan-to-pipeline` (and the scaffolded work-item template) asks for `Who else runs this:` on items that change a concept body or other public instructions; `scripts/lint.py` warns when an item under `work/1-ready` or `work/2-active` touching concept bodies lacks it; `AGENTS.md` Test operation: the away fixture differs from home in its slow step or wait, and is graded on outcome. Pressure test: plan an item from a home-repo incident; blind vs with rule, graded on whether the plan names a different project kind and changes the rule for it. Lint rule, test first: warn for an item under `work/1-ready` or `work/2-active` whose text names a path under `concepts/` or a public skill name from `concepts/public-skills.json` and that has no `Who else runs this:` line; finished and dropped items are not checked. Extend 217's `bc-code-review` sentence so a reviewer of a concept-body change also flags a rule that only fits the project it came from; test it by adding a planted home-only rule (one that names this repository's own folder as the only place work can live) to 217's review-check fixture: it is flagged, and a rule with a stated fallback is not. Done when the lint test fails before and passes after, the template and planner ask for the line, `AGENTS.md` carries the away-fixture sentence, and the planning pressure test and the extended review-check fixture pass with the rule. Out of scope: making the lint finding an error; checking drafts.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 16 runs (eight scenarios, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of drain run 1 | every item of run 1 | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release per drain run (owner, 2026-12-10: three runs) | every item of run 1 | none inside this item |

## Replan notes

### 2026-12-10

Trigger: the first plan review found the reversed edge scenario unnamed; the recheck found a path nobody had modelled: the closeout-review exclusion ("the items' own files") also covers edits to an open item's requirements, which must still be reviewed. Reviews: run folder `review/`, `review2/`, `review3/recheck.md` of the 2026-12-10 rigidity audit. Owner's choice (2026-12-10): apply the named corrections, no third full plan review; one short review of the two publishing steps (in 217 and 222). Expected change: the named corrections to the step text; the check moves from the plan to the built diff.

## Outcome

Four steps: conditional kernel inbox sentence, conditional GitHub 403 wording, optional search registration, the team-repository replay paragraph, and planning for other projects (`Who else runs this:` line in the planner and templates, a lint warning, and the review flag for narrow home-only rules). The planning retry proved one unlike project kind but not two; recorded in `bc-plan-to-pipeline/CONCEPT.md`. The remote-tip replay arm showed no lift over blind (dry-run evidence).

Spent: 4h 33m active, 103M tokens, $28.12 (estimated; pi 20 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
