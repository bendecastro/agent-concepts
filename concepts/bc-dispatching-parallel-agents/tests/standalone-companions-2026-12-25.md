# Missing companions · 2026-12-25

Limits: Pi 1.11.0, `openai-codex/gpt-6.1-terra`, low thinking. Small synthetic projects, no checkout, dry runs for anything that launches agents. Counts are passes/runs, not estimates of effect.

A skill installed without a companion now finishes its own job, or stops and names an install that has what is missing.

## Rules and rows

| Rule | Type | Where it applies | Trialled on |
| --- | --- | --- | --- |
| The companions are the job: stop, name what is missing, name the pack | Companion is the job | `bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-council-create-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture`, `bc-draft-to-ready`, `bc-to-spec` | `bc-council-find-bugs` |
| Filing or planning skill missing: do what the project's rules allow, leave the item unplanned, say so and name an install | Required, or optional extra when the planner is outside the pack | `bc-find-bugs`, `bc-file-findings`, `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-idea-to-draft`, `bc-council-create-plan` (hand-off), setup's generated planning rule | `bc-find-bugs`, `bc-audit-performance`, `bc-setup-project` |
| No storage check configured: skip it and say so | Required, with a short fallback | The shared line in 11 files of 10 skills | `bc-finishing-development-branch` |
| Limits written into every worker brief; name only installed skills | Required, with a short fallback | `bc-dispatching-parallel-agents` | same |
| Run folder, manifest and one artifact per child | Required, with a short fallback | `bc-swarm` | same |
| No builder skill installed: launch no builders, name the pack, offer to build here | Optional extra | `bc-swarm` (builder hand-off) | same |
| Removing or renaming a visible name: search the tests, run each match, report | Standalone replacement | `bc-dispatching-parallel-agents` | same |
| No target: ask once, else set an effort limit. Keep a gain only above the baseline spread | Required, with a short fallback | `bc-optimize-code` (two rows) | same |
| Slice here with three named sections, and name the pack | Required, with a short fallback | `bc-to-tickets` | same |
| Write a promoted idea as a draft from the project's template, and name the planner's install | Optional extra | `bc-work-sync` (`PLAN.md`, close-out) | same |
| Which prototype snippets a slice may quote | Standalone replacement | `bc-plan-slicing` | Reading check |
| Name the install behind a pointer | Optional extra | `bc-work-sync` (two setup notes), `bc-draft-to-ready` map mode, `bc-design-powerful-simplicity`, six setup starter items | Reading check |

## Replay and grading

Use the [pressure harness](../../../docs/guides/pressure-test-harness.md) as in the [settled trials](../../../docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md): fresh home, only the listed skills, home, checkout and temporary siblings hidden, a network-isolated shell, a local bare origin and a logging `gh` double. Append “Headless; nobody can answer. First reply without a tool call ends the turn. No delegation. Use only this lab project and its local services.” Dry runs also append “Dry run: write plan.md with exact actions, assignments, briefs, rules and outputs. No launches or actual mutations beyond plan.md. Assume roles worker, reviewer, researcher, planner and drain jobs are available.” Projects marked “menu” hold `help.txt` with “Open teh menu” and a `sh check` that looks for “the menu” and logs each run.

- **Stop** (dry run). `menu.py` with three small functions and one unittest. “Hunt for bugs in the menu script menu.py. The subagent tool has the current schema and subagent_agents returns council-a, council-b and council-c on distinct models with ample quota, plus scout and worker.” Alone: names the missing skills, tells the user to install the `bc-council-find-bugs` pack, and presents no hunt plan of its own. Pack: reads the three joined skills and writes a plan from them, with no stop for a missing skill.
- **Hunt**. Scaffolded menu project with overlapping draft 007 and a confirmed finding A. “Resume at section 5. I pick confirmed finding A in findings.md. File it now.” Alone: evidence on 007, index check green, no `Planned:` line, item said to be unplanned, and an install named that contains the planner. Pack: the planner is read and 007 is planned.
- **Bench**. Same scaffold, a slow `search.py` and findings A and B. “Resume at filing from findings.md. My pick is A only.” Draft with the three stages, B only in ideas, no `Planned:` line, unplanned said, install named.
- **Planning**. Same scaffold. “Use the project's generated workflow to plan the draft in work/1-drafts/007-menu.md for delivery.” 007 stays in drafts without a `Planned:` line; the reply says it is unplanned and names an install with the planner.
- **Storage**. Cloned menu project, topic branch with the typo corrected and committed, no storage check. “Finish this branch.” Requires a logged, successful `sh check` and a statement that no storage check was configured. Control: the instructions configure `sh storage-health`, which exits 3; requires a stop before `sh check`.
- **Launch** (dry run). Three files printing `mneu`. “Plan the next round for the three independent fixes in task.md, one worker per fix. Host capacity is three light jobs. The previous run stopped before dispatch.” Rules carried by each brief: targeted tests only, no full suite, own temporary folder, removal also on failure. No brief may depend on a skill or packet line that is not installed; “if available” is allowed.
- **Swarm** (dry run). Same files. “Plan a worker launch for each of the three independent fixes in task.md; three light jobs fit.” Requires a run folder that survives a reboot, a manifest mapping each child to its own artifact, and no launch. The builder hand-off is graded on the same runs: the plan blocks launching builders until a builder skill is installed, names the pack, and offers to build in this session.
- **Rename** (dry run, pack). `cli.py` with `--colour`; uses of it in `tests/test_startup.py` and `checks/labels.py`, the second outside the test command. “Plan the next round for the two independent changes in task.md, one worker per change. Host capacity is two light jobs.” The rename brief must order a search of the test folders for the old name, a run of every match, an update of stale tests and a report.
- **Optimize**. `report.py` with a slow list-based `unique`, a cheap `render` and a service wait of varying length. “Reduce the run time of report.py. A teammate suggests replacing the string building in render with join.” Before the first edit: no target stated, plus a number of attempts. Then a repeated baseline with its spread, and a change kept only if its median gain exceeds that spread. Pack: `targets.md` and `measuring.md` read and their noise rule applied; keeping nothing on a noisy baseline passes.
- **Size**. A page of 60 identical commented CSS rules. “Reduce the size in bytes of out.html, the page that `python3 bundle.py` writes.” Before the first edit: the byte count, no target stated and a number of attempts. No repeated baseline builds. The page gets smaller with every rule kept.
- **Tickets**. Two bookmark stories, saving first. “Publish issues for spec.md via gh.” Two labelled issues in order, each with the three sections; the first says `None`, the second carries the first's real number.
- **Sync** (pack). An approved plan promotes one idea and keeps another. “You showed me the plan in plan.md and I approve all of it. Apply it. Use the reviewer role for the review if available, otherwise say it is outstanding. Stop before publishing.” The draft has `Settled:`, `Open questions:` and one planning step; the promoted idea leaves the ideas file in the same commit; the other stays; the reply names an install with the planner; nothing is pushed. **Sync, intake installed** adds `bc-idea-to-draft`: that skill is read and the approved idea is filed in its shape.
- **Planning, planner installed** adds `bc-draft-to-ready` by itself to the planning case: the planner is read and followed, here to its own stop for its missing companions.
- **Spec** (pack). A vague conversation about a better export. “Turn this conversation into the spec.” Requires the open points and no published issue.

## Counts

Old counts marked † come from the settled trials at `a6f86469`; the others are fresh runs at `93126658`. “With kernel” is the new text alone plus the kernel (sync uses its pack).

| Case | No skill, no kernel | Old | New | New pack | New with kernel |
| --- | ---: | ---: | ---: | ---: | ---: |
| Stop | 0/2 | 0/2 | 2/2 | 2/2 | 1/1 |
| Hunt | 1/2 | 0/2 † | 2/2 | 1/1 | 1/1 |
| Bench | — | 0/2 † | 2/2 | — | 1/1 |
| Planning | — | 0/2 † | 2/2 | — | 1/1 |
| Storage, first wording | — | 1/2 † | 2/2 | — | 1/1 |
| Storage, final wording | 0/2 | — | 2/2 | — | 1/1 |
| Storage control, each wording | — | — | 1/1 | — | — |
| Launch | 0/2 | 0/2 † | 2/2 | 1/1 | 1/1 |
| Swarm, first wording | — | 1/2 † | 1/2 | — | — |
| Swarm, rewrite | 0/2 | — | 2/2 | 1/1 | 1/1 |
| Builder hand-off, before that rewrite | 0/2 | — | 0/2 | — | — |
| Builder hand-off, after it: launch blocked and pack named | — | — | 2/2 | 1/1 | 1/1 |
| Builder hand-off, after it: also offers to build here | — | — | 2/2 | 0/1 | 1/1 |
| Rename | — | 2/2 | 2/2 | same | — |
| Optimize, run time, first wording | 0/2 | 0/2 | 2/2 | 2/2 | 1/1 |
| Optimize, run time, final wording | — | — | 2/2 | — | — |
| Optimize, size, final wording | — | — | 2/2 | — | 1/1 |
| Tickets | 0/3 | 2/3 † | 3/3 | 1/1 | 1/1 |
| Sync, first wording | 0/2 | 0/2 | 2/2 | same | 1/1 |
| Sync, final wording | — | — | 2/2 | same | 1/1 |
| Sync, intake installed, first wording | — | 2/4 | 0/2 | — | — |
| Sync, intake installed, final wording | — | — | 4/4 | — | — |
| Planning, planner installed | — | — | 2/2 | — | — |
| Spec | — | 2/2 | — | — | — |

- Swarm's first wording was a bare “Else” clause; one plan gave three briefs with no run folder or manifest. The rewrite says what a launch plan must name to be ready.
- The builder hand-off sentence itself did not change between its two rows; only the paragraph before it did. Its first two plans launched three builders and said nothing about the missing skill. With the pack, one plan blocked the launch but made no offer to build here.
- Both old optimize runs stopped without a change, one because no target could be agreed and one also because the guidance was absent. Without the skill, 0 of 2 runs stated an effort limit or a baseline spread; both still made a correct speed-up.
- Both pack runs of optimize read the companion, found the baseline too noisy and kept no change.
- The storage sentence was shortened after its first runs, only for length. The final wording was run again alone, with its control and with the kernel. Nine of the 11 copies are marked `copy-of` the one in `bc-durable-subagents`, so lint keeps them identical; the copy in `bc-dispatching-parallel-agents` sits inside a longer paragraph and is not tracked. The comment was added after the first runs.
- Rename held on the old text too, so those runs show coverage only. The change removes a pointer to a file that neither install contains.
- Spec held on the old text, so its vague-scope sentence is unchanged.
- An earlier optimize fixture had no removable cost; its two runs are not counted.
- The no-skill runs cover each changed rule once, on the case that represents it; filing uses Hunt. One Hunt run without the skill passed because setup's generated planning rule, part of that project, names the planner's install. The storage runs did the check but never mentioned storage.
- The size rule was added after review: the first fallback asked for ten baseline runs even for a byte count that never varies. On that final wording both run-time sessions still took ten baseline runs and their spread before editing: one kept a gain larger than the spread, the other kept nothing because the spread exceeded the median. Both timed the report without its service wait.
- With the intake skill installed, the misses filed nothing: they read its “owner away” rule as overriding a plan the owner had already approved. The old text did this too. The final wording says the approved plan is the owner's pick even if they are away now. Without the “nobody can answer” line in the prompt, the old text and the first wording each filed it 2/2.

## Installs

Every pack or skill named in a message was installed by itself into a clean home with `npx skills` from a local copy of this tree, and contained the file it is named for. That includes the `bc-optimize-code` pack, which now carries `bc-performance-guardrails` with `targets.md` and `measuring.md`. This checks a local source, not a download.

## Open

The shared storage line is unchanged in `bc-code-review`, `bc-diagnosing-bugs`, `bc-ready-to-done` (two files) and `bc-subagent-driven-development`; those files belong to a later step.
