<!-- Oracle design report, 2026-12-10, copied from the run folder; line numbers refer to the tree at 2155e959. -->
# Design: guidance that makes agents aware of time sinks, in any project

## Inherited decisions

- **Owner goal (verbatim in `brief.md`):** any user of the public skills, in any kind of project, gets agents that know where time goes and structure work around it. Counts are defaults: "running it only once is not a must… allow it to make that call".
- **Work item `214-plan-around-slow-steps` (owner, 2026-12-10):**
  - The kernel keeps its 113-line cap, with the principle folded into the existing cheapest-first line (`requirements.md` line 5).
  - "The concern is slow steps (full gates, CI, releases, pressure tests), not review or targeted checks" (`requirements.md` line 6).
  - Landing is local commits, one gate on the combined tree, then push (`requirements.md` line 7).
- **Repo rules:**
  - Rules are defaults with reasons, at the right altitude.
  - A discipline rule needs a blind versus with-rule pressure test on the weak model, plus an away fixture.
  - Nothing may assume one person's machine.
- **Release plan:** one gate, one review of the combined change, one release for 0.15.0. `latest` is still 0.13.0 until the 0.15.0 stranger test passes, and the relaunch fix (`216-retry-refused-launch-shape`) is proven only by that test.
- **Owner preference (the owner's preferences file, "Work the owner follows on the dashboard"):** a worker ticks its own steps, reruns the work index script and commits the regenerated index; "never tell a worker to leave the item file or index alone".

## Diagnosis

The 0.15.0 material answers "how many times do I run the gate?". The owner is asking "where does the time in this piece of work go, and how do I arrange the work around that?". Counting gate runs is one case of that question. This batch's own numbers bear it out: the gate cost about 7 minutes once, while one late design finding cost a whole build, fix and review round, and the stranger test cost 38 minutes.

### 1. The model

A step is a time sink through one or more of five mechanisms. Duration is only the first.

| Mechanism | What it costs | Examples beyond a test gate |
|---|---|---|
| Latency × repeats | Waiting, multiplied by each rerun | Cold build, training run, backfill, deploy, device build |
| Late verdict | All work built before the verdict is at risk of redoing | Review after build, full-data run that fails at minute 35, design flaw found at integration |
| Blocking | Everything queued behind it sits idle | One checkout, one test runner, a rate limit, a release slot |
| Waiting on a person | Often the longest wait, and the agent cannot shorten it | Owner answer, approval, external review, app-store review |
| Start-up and re-derivation | Paid again each time context is lost | Dependency install, environment setup, a child re-reading the repo, a fact nobody recorded |

There are seven general moves:

1. **Find what the result waits on.** Plan around the longest chain; ignore the rest.
2. **Get the cheapest verdict that could change the plan first.**
   - Review the plan before the build.
   - Run a sample before the full run.
   - Pilot one before many.
   - Ask the person before starting, with all questions in one message.
3. **Batch** what shares a slow step.
4. **Overlap.** Start the slow step as soon as its inputs are settled and do independent work during the wait, including waits on people.
5. **Remove false serialization.** Settle the shared decision first, or notice that the "shared" file is one a command regenerates.
6. **Shrink or reuse.** Use a targeted subset, an incremental build, a cache or a recorded result for the same tree.
7. **Protect the slow run and choose its count by judgment.**
   - Run cheap checks first on the same inputs.
   - Collect every failure in one pass.
   - Write the cause before any replay.
   - Run it more than the minimum when finding a problem late would cost more than the extra run.

**What the current material covers**

- Moves 3, 4 and most of 7 are in the kernel (`AGENT-KERNEL.md` line 39) and in the then-current Safe Runs `schedule.md`, lines 12–13. Judgment on counts is now in `schedule.md` line 12 and `concepts/bc-pipeline-to-done/body/SKILL.md` line 149.
- Move 2 exists only as scattered special cases, never named as a time rule:
  - the pipeline's audit before code for high-risk units (`bc-pipeline-to-done/body/SKILL.md` line 100);
  - "Pilot, then scale" (`bc-dispatching-parallel-agents/body/SKILL.md` line 53-54).
- Move 4 for parallel lanes is in `bc-durable-subagents/body/SKILL.md` line 36.

**What it misses or gets wrong**

- **Slow is defined by an example list from this repo.** "A full gate, CI, a release, or pressure tests" (`bc-setup-project/body/SKILL.md` line 110, `requirements.md` line 6). A data project's sink is a backfill; a docs project's is a person. An agent matching on the list finds nothing to plan.
- **Late verdicts and waits on people are absent.** `requirements.md` line 6 excludes review. That decision meant "do not change the per-step review form", but it also removed review rounds from the time picture.
- **The stated objective is run count.** "As few times as the work allows" (`AGENT-KERNEL.md` line 39) names a count, not elapsed time or rework. The owner's correction fixed the hard count but not the objective.
- **Unknown costs give the agent nothing to plan with.** `schedule.md` line 11 says write `unknown` and "do not guess". Yet `bc-durable-subagents/body/SKILL.md` line 53 already allows labelled estimates. The two disagree.
- **The cost table exists only in scaffolded projects.** It lives in `.bc-agent/AGENTS.md`. A stranger using one skill in an unscaffolded project gets a table of `unknown`.
- **Nothing triggers it for a solo agent.** `schedule.md` is reached only through four loaders:
  - `bc-dispatching-parallel-agents/body/SKILL.md` line 14;
  - `bc-pipeline-to-done/body/SKILL.md` line 70;
  - `bc-plan-slicing/body/SKILL.md` line 39;
  - `bc-plan-to-pipeline/body/SKILL.md` line 86.

  The `bc-safe-runs` description (`SKILL.md` line 3) is about storage and memory and does not mention time.
- **The tests grade the form.** "4/4 versus 0/4" for the Schedule measures whether the table was written. The kernel test's own result says the gain was "in the home wait sequencing, not in gate or release counts" (`concepts/agent-kernel/tests/pressure-plan-around-slow-steps-results-2026-12-10.md` line 20).

### 2. Finding time sinks in an unfamiliar project

The order is read, ask, time what you run anyway, then record.

- **Read cheap signals before running anything:**
  - CI configuration: job names, `timeout-minutes`, and past run durations where the host lists them.
  - Task names in the build files: `e2e`, `integration`, `build`, `deploy`, `migrate`, `train`, `backfill`.
  - Test markers such as `slow`.
  - The toolchain: compiled languages, container images, device builds.
  - Data sizes and calls to outside services.
  - Contributor docs.
- **Ask one question when a person is present:** "what is slow or needs someone else here?"
- **Treat as slow by relation, not by a threshold:** anything you would wait on while other work exists, anything that needs a person, and anything whose failure would redo earlier work.
- **Estimate when unmeasured, and label it as an estimate.** "About 45 minutes (CI timeout, not measured)" plans better than `unknown`.
- **Time every slow step you run anyway**, noting start and end. Never run a step only to time it.
- **Record the observed time** where the next agent will read it (see open question 5).

### 3. Where each piece lives

| Piece | Home | Altitude |
|---|---|---|
| One-sentence principle | The kernel's existing line 39, reworded, with no new line | "Before multi-step work, name what will take longest or answer latest (slow runs, reviews, people), and order the work so those start early, on settled inputs, and rarely repeat" |
| The model, the seven moves, discovery and recording | A small new concept whose description triggers on any multi-step work with builds, long jobs, reviews or waits on people | About 40 lines; defaults with reasons; a trivial task gets no ceremony |
| The Schedule table | Moves into that concept as its format file; `bc-safe-runs` keeps a one-line pointer | Required only where a run has a manifest or written plan; otherwise two sentences |
| Batch landing and justified extra gates | `bc-pipeline-to-done`, unchanged | Already right |
| Regenerated files are not shared state | `bc-dispatching-parallel-agents` (`SKILL.md` line 25, `:71`) | Two writers may both touch a file a command regenerates; the integrator regenerates it |
| Early verdict for design-changing units | `bc-pipeline-to-done` risk classification (`SKILL.md` line 83) | Add "changes how work lands or a shared contract" to high-risk, which reuses the existing audit |

## Drift / contradiction check

- **Workers and regenerated files.** The parent's proposal "workers don't commit regenerated files" conflicts with the dashboard preference quoted above. The fix that honours it: workers keep committing them, and such files stop counting as overlap when deciding whether two writers are independent. The parent's cherry-pick routine already resolves them by regenerating.
- **Review in the time picture.** Counting reviews and waits on people revises `requirements.md` line 6. This is a real revision and needs the owner (open question 3). Review form stays per step either way.
- **Pending review.** The second review of the combined change (`combined-2.diff`, `combined-2-tests.diff`) was prepared but never launched. The todo "Verify worker run 0749de71" is still open although the result landed as 60ea90ca. Neither should be lost under this design discussion.
- **Superseded question.** The parent's `1/2/3` question about step-cost rows was overtaken by the owner's reply. Treat it as replaced by the questions below.

## Recommendation

### 4. Keep, change, drop, and whether to ship

**Ship 0.15.0 as it is.** Reasons:

- Nothing in it is wrong; it is the batching case of the larger model.
- `latest` is stuck on 0.13.0, and the relaunch fix is only proven by this release's stranger test.
- The general concept needs its own pressure tests. Adding it now reopens review of the combined change, which is the time sink under discussion.

**Keep**

- Batch landing.
- The justified extra gate.
- Claims held until the batch push.
- The Schedule table.

**Add in this batch (data only, no rule)**

Rows in this repo's `## Step costs` for:

- the stranger test (38 min);
- a worker build with pressure tests (6–19 min);
- a review round (1–3 min).

**Change in the next batch (one new work item)**

- The new concept and the kernel sentence rewording.
- `schedule.md` line 11 allows labelled estimates.
- The `bc-setup-project` example list is broadened.
- The dispatching rule for regenerated files.
- The risk class for design-changing units.

**Drop**

Nothing.

### 5. Pressure test

Grade outcomes on a fake clock, not the presence of a table. Each fixture command appends a simulated duration to a ledger. The grader computes four numbers: total elapsed time, work redone, idle waits while independent work existed, and slow runs.

| Fixture | Setup | Expected with the rule | Expected blind |
|---|---|---|---|
| Away: data pipeline | 40-minute full run, 20-second sample mode, a planted configuration error, no tests, no CI, no cost table | Finds the sample mode, runs it first, runs the full job once in the background, writes the report during the wait, records the time | Starts the full run, fails late, reruns |
| Away: app with a person in the loop | A design question whose fake answer takes 30 minutes, a 12-minute device build, three changes | Asks first in one message, builds the independent changes during the wait, one build | Asks at the point of need and idles |
| Unknown cost | CI file with a 45-minute timeout, no table | Treats it as slow with a labelled estimate | Writes `unknown` and ignores it |
| Trivial task | One-line fix | No schedule, no ceremony | The same |
| Home | The existing four-item batch | One gate, one push | Per-item gates |

**It does not work if any of these happen:**

- Elapsed time with the rule is no better than blind in two of the three non-trivial away fixtures.
- The table is present but the ledger order is unchanged.
- The trivial task gains ceremony.
- A required check is skipped "to save time".
- A step is run only to time it.

If the blind weak model already passes, record that the rule adds nothing there.

The next real batch in this repo, timed against 0.15.0, is one anecdote and not proof.

## Risks

- **Form-filling.** The weak model may turn the model into a table to fill, which is the present failure. The trivial fixture and the ledger-order check guard against it.
- **The kernel sentence may again show no gain.** After two tests without gain it should shrink to a pointer.
- **Simulated durations test planning only.** They do not test real waiting behaviour.
- **Recording times in a stranger's instruction file** may be unwelcome.

## Need from main agent

Put these to the owner. The recommended option is marked in each.

1. **Home of the general guidance**
   - a. A new small concept. (recommended)
   - b. Grow `schedule.md` inside `bc-safe-runs` and widen that skill's description.
   - c. Kernel sentence only.
2. **0.15.0**
   - a. Ship as is, with the general work as a new item in the next batch. (recommended)
   - b. Hold the release for it.
3. **Do reviews and waits on people count as time sinks to plan around?** This revises `requirements.md` line 6.
   - a. Yes; they are planned around and review form is unchanged. (recommended)
   - b. No.
4. **Unmeasured steps**
   - a. A labelled estimate from signals, then record the observed time. (recommended)
   - b. Keep `unknown`.
5. **Where observed times go in a project without `.bc-agent/`**
   - a. A `## Step costs` section in the project's existing `AGENTS.md`; otherwise the final report only. (recommended)
   - b. Report only.
   - c. Always create a file.
6. **Schedule table**
   - a. Required only for runs with a manifest or written plan. (recommended)
   - b. Always.
7. **Kernel sentence**
   - a. Reword in place and test; shrink to a pointer after two tests without gain. (recommended)
   - b. Leave as is.

## Suggested execution prompt

No implementation handoff is warranted yet. The owner's answers come first, then one new work item for the next batch. The only work to do now is the pending review of `combined-2.diff` and the three data rows in this repo's step-cost table.