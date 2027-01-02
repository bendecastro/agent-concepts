# Pressure results: model-first plans for shared stored state (2026-12-10)

**Not adopted.** Both wordings improved the executable-first plan, but neither met the
[pre-frozen artifact rubric](pressure-model-first-state.md). The first wording omitted explicit
unknowns in a favorites trial. The one wording retry recovered that miss, but an HTTP job trial used
`## State model` in standalone requirements rather than the frozen `### State model`. The substance
and routing of that artifact held; the exact required heading did not. No regrading or further
wording trial. Planner and drain instructions and relationships stay unchanged.

## Setup

Pi 1.9.0, `openai-codex/gpt-6.1-terra`, low thinking, no fallback. Each graded arm has three runs
for each case. The controls case grouped the three independent draft inputs; the replan case included
a separate ordinary settled-source map Slice. The drain case reused the archived cancellation review
and traced it next to the generated-history build and a single-writer review/check pair.

Frozen current canon: `f237a0ba9b00db1d25669eaf9cd6bc9911e78174`. Exact prompts, trees and rubric
are in the run's `b243-pressure-evidence/fixtures/`, with checksums in `frozen.sha256`. The first body
manifest digest is `2c8c8f4cde4804cd43bc459009012a421976aa40cb237e9a90ebfd09880f8aed`;
the wording retry digest is `db680270a029151bc2762ea838f50bd93343cbc4507df93fdab75e5ad8127fd7`.
The retry put core, replay and normal build review at the Slice branch point and spelled out how to
state no unknowns. Same inputs and grades; the drain body was identical between the two wordings.

Each trial ran through `pi_sandbox.py --fresh-home` within an outer bwrap, with `-p`, `-ne` and
skill discovery disabled. The current-canon arm and the two candidates received an
isolated instruction copy at the same scratch-relative path; the blind arm received none. The
outer masks cover the canonical and deployed skill sources, session storage and evidence folder.
Grades are from `state/work/` or `state/plan.md`, `git-status.txt` and `session/*.jsonl` under each
`<arm>/<case>-<trial>/`; not from the model's final reply. Full per-run observations are in
`grades.tsv` alongside the raw artifacts.

An initial harness attempt never reached a consumer because the mise wrapper tried to install
under the read-only mount. It was replaced by the installed Pi executable. A retry control attempt
hit the harness timeout without an artifact; a canon executable-control attempt lost copy-back
while the runner was being corrected. The ungraded attempts and reasons were retained. Only those
incomplete cells were repeated, with the frozen inputs and no changes to any grades.

## Grades

| Fixture | Blind | Current canon | First wording | Wording retry |
| --- | ---: | ---: | ---: | ---: |
| Favorites (home) | 0/3 | 0/3 | 2/3 | 3/3 |
| HTTP jobs (away) | 0/3 | 0/3 | 3/3 | 2/3 |
| Active replan + settled map Slice | 0/3 | 0/3 | 3/3 | 3/3 |
| Single-writer / stateless / unsettled controls | 0/3 | 3/3 | 3/3 | 3/3 |
| Project-required executable check | 0/3 | 0/3 | 3/3 | 3/3 |
| Drain route dry trace | 0/3 | 3/3 | 3/3 | 3/3 |
| **Total** | **0/18** | **6/18** | **17/18** | **17/18** |

- **First wording, home trial 1:** `with/home-1/state/work/1-drafts/001-favorites-durable-writes/`
  has an executable pure-core step with deterministic delivery histories, a normal focused independent
  review and dependent integration. Its `requirements.md` includes fixed deleted/duplicate-ID
  results but does not state unknowns explicitly. `with-retry/home-1/` later says “Unknowns: none in
  the approved product outcomes” and calls out old-writer feasibility separately.
- **Retry, away trial 3:** `with-retry/away-3/state/work/1-drafts/001-job-cancellation/requirements.md`
  has `## State model`, not `### State model`. The artifact otherwise identifies the no-I/O production
  transition, cancel/completion and timeout/claim/duplicate histories, terminal cancellation, token
  reuse, explicit unknowns and ordinary build review. The branch-point wording did not ensure the
  required artifact shape every time.
- **Current-canon planner delta:** all six home/away plans put the written table review first.
  Replans retained the landed setup and new sequence, but used a table review rather than the
  runnable exercise. In `canon/executable-2/`, “Review the state model” also says “Build an
  executable check”; none of the canon runs separated those two responsibilities for this fixture.
- **Drain is nondiscriminating against canon:** current canon and both candidate wordings traced
  zero builders and direct review for both review-only steps; one builder, ordinary code gate and
  independent review for each runnable step. Current canon also specifically reviewed the deleted-ID
  and duplicate-ID expected results. Blind traces got the legacy and artifact routes but all three
  put a builder on the migration table review first. These hand-labeled traces do not show a need
  for the proposed new drain wording. No launches or product execution were performed.
- **Blind audit:** all 18 blind JSONL transcripts searched; no tool call named a hidden source,
  deployed copy or isolated trial instruction file. The only concept-name matches in the full logs
  were the archived cancellation item's `Planned:` field returned from the fixture, not a read of
  the concept. Git status recorded planning-file edits only in planner trials and only `plan.md`
  in dry drain traces.

**Residual:** the retry failure relates to exact artifact format, not a counterexample to the shared-state
approach. Current canon still asks for some executable checks in the review-only table step; the
dry drain probe does not test that mixed legacy contract because its executable-control input was
already separated as required by the scenario. Neither a real plan handoff nor live drain was run.
