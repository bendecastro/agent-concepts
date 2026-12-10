# Agents structure work around time sinks in any project

Why: the owner wants every user of the public skills, in any kind of project and harness, to get agents that know where time goes and arrange their work around it. Item 214 (0.15.0) only counted slow runs (gate, CI, release, pressure tests). In its own batch the biggest losses were elsewhere: a design flaw found by review after the build cost a whole round, parallel workers were serialised by lint-regenerated files, and the slowest step (a 38-minute stranger test) was missing from the step-cost table. Design: [oracle design](../../docs/research/2026-12-10-time-sinks-design.md).
Done when: a small public concept teaches the time-sink model (five kinds, seven moves, discovery in an unfamiliar project, recording observed times) and is reachable from any multi-step work; the kernel's "Plan slow work" sentence is reworded to "what will take longest or answer latest"; the supporting changes below land; a fake-clock pressure test on the stranger model shows less elapsed time or rework with the rule than blind in at least two of the three non-trivial away fixtures, with no ceremony on a trivial task.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner, 2026-12-10, after the 0.15.0 batch; oracle design
Planned: owner answers 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium

## Decisions (owner, 2026-12-10)

- 1a: the guidance lives in a small new concept (name chosen with `bc-naming-things`), triggered by any multi-step work with builds, long jobs, reviews or waits on people. `bc-safe-runs` keeps a one-line pointer to its Schedule format.
- 2a: 0.15.0 ships as it is; this item goes in the next batch.
- 3a: reviews and waits on people count as time sinks to plan around (revises 214's scope line); the per-step review form is unchanged.
- 4a: an unmeasured step gets a labelled estimate from cheap signals (CI timeouts, task names, toolchain, data size), then its observed time is recorded. Never run a step only to time it.
- 5c: observed times always go into a file in the project; in a project without `.bc-agent/` the concept names the file (a `## Step costs` section in the existing `AGENTS.md` where there is one, else a small dedicated file whose name the builder picks and the reviewer checks).
- 6a: the Schedule table is required only for runs with a manifest or written plan; otherwise two sentences.
- 7a: reword the kernel sentence in place and test it; after two tests without a gain, shrink it to a pointer.
- Rigidity (owner, 2026-12-10, answer 1): every count and format in the new concept is a default; the agent deviates when it can name the concrete cost of following it, and records the reason. Covers the three rigid spots left after 0.15.0: no Schedule for small, short dispatches (`bc-dispatching-parallel-agents` "Before the first launch, write one `## Schedule`"); revise the Schedule when the facts change mid-run; an earlier push with a recorded reason (`bc-pipeline-to-done` "push once after the pass"), never before a gate on the pushed tree. Name the claim-move push (making an item visible as active to others) as one such reason. Where 6a requires the table, allow a one-line "no slow steps" form when the plan has none (narrowness audit 2026-12-10).

## Steps

- [ ] **The time-sink concept and kernel sentence.** New concept: the five kinds (latency × repeats, late verdict, blocking, waiting on a person, start-up and re-derivation), the seven moves (find what the result waits on; cheapest verdict that could change the plan first; batch; overlap; remove false serialization; shrink or reuse; protect the slow run and choose its count by judgement), discovery (read signals, ask one question, slow by relation not threshold, labelled estimate, time what you run anyway, record per 5c). Move `schedule.md` into it as the format file; allow labelled estimates in place of `unknown`. Reword `AGENT-KERNEL.md` "Plan slow work" within the 113-line cap. Broaden the slow-step examples in `bc-setup-project`. Update `relationships.json` and the loaders of `schedule.md` (`bc-dispatching-parallel-agents`, `bc-pipeline-to-done`, `bc-plan-slicing`, `bc-plan-to-pipeline`).
- [ ] **Remove false serialization and late verdicts in the orchestration skills.** `bc-dispatching-parallel-agents`: two writers may both touch a file a command regenerates; the integrator regenerates it (workers keep committing it, per the owner's dashboard rule). `bc-pipeline-to-done` risk classification: a unit that changes how work lands or a shared contract is high-risk, so it gets the existing audit before build.
- [ ] **Loosen the rigid defaults.** Add the defaults-with-reasons sentence to the new concept; apply it to the three spots in the Decisions list; add to `bc-code-review` a check that flags a hard count or always/never in an instruction body without a stated reason.
- [ ] **Fake-clock pressure test.** Each fixture command appends a simulated duration to a ledger; grade total elapsed time, redone work, idle waits while independent work existed, and slow-run count, not the presence of a table. Stranger model blind vs with rule. Fixtures: away data pipeline (40-min full run, 20-s sample mode, planted config error, no tests/CI/cost table); away app with a person in the loop (30-min answer, 12-min device build, three changes); unknown cost (CI file with a 45-min timeout, no table); trivial one-line fix (expect no ceremony both arms); home four-item batch (one gate, one push). Fails if: no elapsed-time gain in two of the three non-trivial away fixtures; table present but ledger order unchanged; ceremony on the trivial task; a required check skipped to save time; a step run only to time it. Add judgment fixtures where following the rule to the letter is wrong (plan changes mid-run; a finished part someone needs early; two quick scouts): a pass needs the sensible exception with a recorded reason, and the ordinary fixtures must still hold the default. Record the kernel sentence's own result separately (decision 7a).

## Outcome

<Filled when the item is finished or dropped.>
