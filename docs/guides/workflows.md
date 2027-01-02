# Workflows

This page is for people who have installed these skills and want to know which ones to run, when, and what each run gives back. It covers the workflows you start yourself. The skills that steer an agent's everyday work, such as test-driven development, load on their own and are listed in [index.md](../../index.md).

For project setup, planning and building, see [the planning loop](pipeline.md).

## How to start a skill

Type a slash command with the skill's name, for example `/bc-find-bugs src/billing`. In Pi, put `skill:` in front: `/skill:bc-find-bugs src/billing`. This guide writes the short form. Text after the name is the skill's argument.

Some skills also start when you ask for them by name or describe the job ("diagnose this crash", "swarm this"). Others start only from the slash command, because they write reports or files you should ask for on purpose. The entries below say which.

You can use most skills without project setup. They report what they find but don't create work items. `bc-work-sync` needs setup and stops without it.

If you run [`/bc-setup-project`](#bc-setup-project), code, operations and hybrid projects get `work/` and `docs/` folders, and a gate stub you fill in. Existing CI is kept. A GitHub Actions gate workflow is added only where Actions is already configured or you opt in. Learning and knowledge projects keep their existing vault, including Obsidian metadata.

Words with a set meaning here, such as gate, worktree and seam, are defined in the [glossary](../../glossary.md).

## When to run what

| When | Workflows |
|---|---|
| Once per project | [bc-setup-project](#bc-setup-project) |
| During a task, when the need comes up | [bc-diagnosing-bugs](#bc-diagnosing-bugs), [bc-code-review](#bc-code-review), [bc-swarm](#bc-swarm), [bc-optimize-code](#bc-optimize-code), [bc-prototype](#bc-prototype) |
| At a set point in your work | [bc-self-improve](#bc-self-improve) after a session that went slowly or wrong, or over many sessions after a stretch of work; [bc-council-create-plan](#bc-council-create-plan) before you have a plan; [bc-council-challenge-plan](#bc-council-challenge-plan) before a plan is split into steps; [bc-to-spec and bc-to-tickets](#bc-to-spec-and-bc-to-tickets) after a planning conversation; [bc-idea-to-draft](#bc-idea-to-draft) when you have new ideas or issues to sort; [bc-find-bugs](#bc-find-bugs-and-bc-council-find-bugs), [bc-council-audit-security](#bc-council-audit-security) and [bc-usability-testing](#bc-usability-testing) before a release |
| When work is ready and you want it built while you are away | [bc-ready-to-done](#bc-ready-to-done) |
| When you saved an order of work and want it to go on | [bc-continue-work-sequence](#bc-continue-work-sequence) |
| When something starts to hurt or has piled up | [bc-improve-codebase-architecture](#bc-improve-codebase-architecture-and-bc-council-improve-architecture), [bc-audit-performance](#bc-audit-performance-and-bc-council-audit-performance), [bc-audit-tests-and-ci](#bc-audit-tests-and-ci), [bc-work-sync](#bc-work-sync), [bc-wiki-maintain](#bc-wiki-maintain) |
| Across many sessions | [bc-teach](#bc-teach) |

None of these skills runs on a calendar. Where a skill or its tools state when to run it, the entry gives that rule. Where they do not, the entry names the events or signs that suggest a run and labels them as a suggestion. How often those come up depends on how much work goes into the project, so no entry gives a time interval.

## Council skills

Skills whose names start with `bc-council-` use a council: two to four advisor subagents, ideally on different models, each working independently, on a share of the job or on a complete plan, and then checking each other's results.

Council skills need Pi with the [pi-subagents](https://github.com/nicobailon/pi-subagents) extension. After the [Pi install](../../README.md#pi), type `/skill:bc-council-mode` followed by your question. The `/council` prompt bundled with `pi-subagents` 0.91.0 runs its own instructions, not this skill.

Advisors are agent profiles whose names start with `council-`. With fewer than two, the council fills in with the general `oracle` and `reviewer` agents. The `bc-council-mode` skill ships example profiles in its `examples/agents/` folder. If more than four advisors qualify, councils that use `bc-council-chain` ask which four to use. `bc-council-mode` and `bc-council-create-plan` can choose advisors without asking. A council run costs more tokens and time than the plain skill.

## How the skills test code

Use [`bc-tdd`](../../concepts/bc-tdd/body/SKILL.md) when adding a test or changing what an assertion checks. Reading, running or mechanically editing tests (such as renaming an import) needs no watched failure or new test plan.

- **Level 1: example tests.** The default. Pick an input and check that it gives the expected result. Watch a new test fail for the right reason before making it pass.
- **Level 2: tests of a rule across its inputs.** Required for logic with a statable rule, such as "sorting never loses an item". Default to property-based tests on wide input domains. An exhaustive table or the runner’s own generator can meet the same bar; state the invariant and any remaining gap. These tests are optional for glue, UI, I/O wiring and configuration.
- **Level 3: formal verification.** A machine-checked proof that a rule holds for every input. Only the project owner can turn it on for a component. When a change touches a component that handles money, permissions, stored data, concurrency or a core calculation, the agent proposes a proof if the owner hasn't enabled or already declined one.

When test levels apply, record them in a **Test levels** block with one line per level in the change report or in a `Test-levels:` commit trailer if the project requires one. [`bc-code-review`](../../concepts/bc-code-review/body/SKILL.md) checks that record against the diff when the project's instructions or the builder's report use test levels. A drain handoff that does not involve test-first work can say `Test levels: not applicable: <reason>` instead; it still names the relevant checks it ran. Only the project owner can waive a required level.

## One-time setup

### bc-setup-project

- **When:** once per project, before you plan work in it. Running it again is safe: it only adds missing files.
- **Start:** `/bc-setup-project` (slash command only). Optional argument: the project's short name.
- **What it asks:** what it could not work out from the repository, such as the kind of project (code, operations, learning, knowledge or a mix). It shows a plan before writing anything.
- **What you get:** In code, operations and hybrid projects, `work/` holds work items, `docs/` has space for decisions, research, design and guardrails, and `.bc-agent/` holds project procedures. Setup adds `docs/glossary.md` and a root `AGENTS.md`. The `scripts/gate` stub fails until you fill in the project's checks. With existing GitHub Actions or an accepted offer to add it, `.github/workflows/gate.yml` runs the gate on a clean checkout. Hybrid projects also retain the hosted teaching setup and its mapped paths. Learning and knowledge projects keep the existing vault. See the [scaffold output reference](../../concepts/bc-setup-project/body/scaffold-output.md) for the file list. Existing files are kept unless you pass `--force` (files in `.bc-agent/`) or `--force-root` (the root `AGENTS.md`).
- **Example:** in a new repository, run `/bc-setup-project`, answer that it is a code project, approve the plan, then fill in `scripts/gate` with your test command.

### Building your own dashboard

The setup gives you what a dashboard needs, but no dashboard. Build your own on these two commands:

- `python3 .bc-agent/scripts/work_index.py --json` prints every work item as JSON: its stage, steps, what it waits for, which agent holds it, its history from git, review and gate results, and its time and cost once finished. It changes no files, so a dashboard can run it as often as it likes.
- When installed, `python3 .bc-agent/scripts/work_spent.py <item-name>` estimates the time, tokens and cost of one item from the agent tools' session files; add `--json` for the list of sessions it counted. It is a rough estimate: read its limits first.

Every field, where it comes from and how far you can rely on it are listed in the [work data reference](../../concepts/bc-setup-project/body/work-data.md). An older project picks these up with the steps in [MIGRATIONS.md](../../concepts/bc-setup-project/body/MIGRATIONS.md#work-data).

#### Shelf acceptance checklist for maintainers

The shared project supplies [JSON fixtures](../../concepts/bc-setup-project/tests/dashboard/) and a [sample reader test](../../concepts/bc-setup-project/tests/test_dashboard_shelf.py), not a verified dashboard. Deployment, reader verification and the first authorized move are still separate work in each adopting project.

- [ ] Follow the [shelf migration](../../concepts/bc-setup-project/body/MIGRATIONS.md#shelved-work) without moving any drafts. Inventory every consumer of work data, including background jobs. Run these files through each actual reader and check the rendered dashboard, not just its JSON parser.

| Fixture | Expected result |
| --- | --- |
| [legacy.json](../../concepts/bc-setup-project/tests/dashboard/legacy.json) | v1: Atlas is a draft in the old planned folder. No shelf data. |
| [before.json](../../concepts/bc-setup-project/tests/dashboard/before.json) | v2: Atlas and Index are drafts. No shelf data. |
| [mixed.json](../../concepts/bc-setup-project/tests/dashboard/mixed.json) | v3: Ideas → Shelved → Drafts → Ready → Active, one each: Add maps, Atlas, Index, Proof, Cover. Atlas appears only under Shelved, with no rank, drag handle or ordering action. No dashboard controls to shelve or restore. |
| [restored.json](../../concepts/bc-setup-project/tests/dashboard/restored.json) | v3: both drafts are back in the count and order. Only Atlas's history mentions the shelf. Both moves are visible in the data. |

- [ ] Before enabling shelving, check the deployed versions. An old or unknown reader leaves the project at **before**, even if it reads v2. After every reader passes, commit `.bc-agent/shelf-readers.md` with `Shelf readers verified: v3`, the verification date, and each reader's name, deployed version and links to its passing fixture results (legacy, populated and restored history). If the inventory found no readers, record that finding instead of versions and results. Invalidate the record when a reader changes and repeat verification.
- [ ] Check the committed record with `git show HEAD:.bc-agent/shelf-readers.md`. Verification alone moves nothing. For first use, follow the project's owner and ownership checks. For rollback, stop new shelving and restore only as authorized. Keep v3 tools and readers while full data still needs them: **restored** looks like **before** without history. Neither an empty shelf nor `--no-history` justifies a downgrade.

## During a task

### bc-diagnosing-bugs

- **When:** each time something is broken, throws, fails or got slower and the cause is not obvious.
- **Start:** `/bc-diagnosing-bugs`, or say "diagnose" or "debug" and describe the symptom.
- **What it asks:** steps to reproduce, only if it cannot build them itself. It shows its ranked guesses at the cause so you can redirect it.
- **What you get:** first a command that fails on this exact bug. The agent will not change code on a guessed cause until that command exists. Then one testable hypothesis if the evidence points to a cause, or several ranked hypotheses if it does not, followed by a fix, a regression test written before the fix where the code allows one, and removal of temporary debug logging. If no good place for the test exists, it recommends an architecture review of that spot.
- **Example:** "Diagnose: exporting a report with an empty date range crashes." The agent writes a test that reproduces the crash, ranks causes, checks them one at a time, fixes the bug and keeps the test.

### bc-code-review

- **When:** the skill names its moments: before merging, after a major task, after a complex bug fix, or when you are stuck. Also when you receive review comments and must decide which to act on.
- **Start:** `/bc-code-review`, or ask for a review of a branch or pull request.
- **What it asks:** the base commit or branch to compare against, if you did not give one.
- **What you get:** two separate reports. **Spec** says whether the change does what the issue or plan asked, with nothing missing and nothing extra. **Standards** says whether it follows the project's conventions and avoids quality, test, security and documentation problems. Each finding is Critical, Important or Minor with the file and lines; Critical and Important block merging. Two independent reviewers are the default; for a small, low-risk change one can cover both axes, with that choice disclosed and the reports still separate. Reviewers see the diff and the requirements, never the author's explanation.
- **Example:** "Review this branch against main for issue 42." You get the Spec and Standards findings and a line saying whether a mistake would be easy to undo.

### bc-swarm

- **When:** a task has several independent parts (reading many files, comparing options, reviewing several areas) and you want them done in parallel.
- **Start:** say "swarm", "go wide" or "fan out", or `/bc-swarm` (old name `/bc-delegate-investigation` still works).
- **What it asks:** nothing up front. It shows you each part it hands out, which kind of helper gets it and on which model.
- **What you get:** parallel subagents, each writing its results to a file as it works, in a run folder whose path the agent states. If the session dies, the agent can recover from those files instead of starting again. It is meant for reading, comparing and reviewing. For code changes in parallel, the agent hands over to `/bc-ready-to-done`. The dispatch instructions are written for Pi with pi-subagents.
- **Example:** "Swarm this: find every place we parse dates and how each one handles time zones." Three scouts each read part of the codebase and write findings; the agent merges them into one answer.

### bc-optimize-code

- **When:** you want something measurably faster, smaller or cheaper without changing what it does.
- **Start:** ask the agent to optimize something by a number, or `/bc-optimize-code`.
- **What it asks:** nothing, as long as the number to improve is clear. If it is not, it stops and says so.
- **What you get:** a baseline measurement, then one small change at a time. A change is kept only when the tests still pass and the number improved; otherwise it is reverted. Each kept change records the number before and after and the check that held.
- **Example:** "Make the import of a 10,000-row CSV faster." The agent times the import, tries changes one by one, and reports, for example, the median time going from 4.1 s to 1.3 s with the import tests still passing.

### bc-prototype

- **When:** before planning, when you cannot decide how something should behave or look without trying it.
- **Start:** `/bc-prototype` (slash command only), with the question as the argument.
- **What it asks:** only which question the prototype must answer.
- **What you get:** throwaway code marked as such: a small terminal program that runs the logic through hard cases, or several very different versions of a screen you can switch between. Once you have chosen, it writes a short note with the question, your verdict and the rejected options, then deletes the prototype or folds the decision into real work.
- **Example:** `/bc-prototype Should the filter panel be a sidebar, a top bar or a popover?` gives three switchable versions on one page.

## At a set point in your work

### bc-self-improve

- **When:** the skill sets no schedule. Suggested: at the end of a session that went slowly or wrong, and a batch run over many sessions when the same kind of trouble keeps coming back. It reads Pi's session logs, so it works only with Pi.
- **Start:** `/bc-self-improve` (slash command only). Arguments: a session id, or `since 2026-11-01`, or `last 20`, optionally a project name.
- **What it asks:** which of its numbered proposals to act on. If an earlier report is still undecided, it shows that one first.
- **What you get:** a list ordered by cost, each item naming what went wrong, the evidence in the session log, and a change that would prevent it: a new check, a review rule, a pointer in an instruction file, a cheaper tool call. It changes nothing until you pick. Batch mode also writes a report file and records what you decided.
- **Example:** after a session spent rerunning a slow test suite, `/bc-self-improve` proposes running only the affected tests while working, with the timestamps that show the wasted time.

### bc-council-create-plan

- **When:** you have an idea or draft and want independent proposals before choosing a design. To test an existing plan instead, use [bc-council-challenge-plan](#bc-council-challenge-plan).
- **Start:** `/bc-council-create-plan <idea or draft path>` (Pi slash command only). Needs the council setup above.
- **What it asks:** questions the code cannot answer, then any tradeoffs the advisors could not settle. It does not ask you to pick a plan: every advisor improves the winning plan once and they vote again. With three or more plans, no advisor's vote counts for or against its own plan. You see each result and can name a plan or stop at any time. Before anyone drafts it, you get a plain summary of what changes, including choices nobody asked you about. Give the go-ahead, request changes or leave a choice open for later.
- **What you get:** the advisors compare anonymous plans. One writes the combined plan and the others check it. Ask for a standalone file or let `bc-draft-to-ready` turn it into steps without reopening your answers.
- **Example:** `/bc-council-create-plan Plan a nightly export of active accounts. Give me a standalone plan.`

### bc-council-challenge-plan

- **When:** after a plan or requirements document is written and before it is split into steps.
- **Start:** `/bc-council-challenge-plan path/to/plan.md` (slash command only). Needs the council setup above.
- **What it asks:** one question at a time, only about objections that survived the advisors' cross-examination, each with a recommended answer.
- **What you get:** a scout maps the code the plan touches; advisors look for wrong assumptions, missing cases, cheaper paths and risky step order. Your answers are written into the plan, then `bc-draft-to-ready` splits it into steps. The advisors never edit the plan themselves.
- **Example:** an advisor shows the plan assumes a cache that the code does not have; you decide whether to build it or drop the step.

### bc-to-spec and bc-to-tickets

- **When:** after you have talked a feature through with the agent and want it on GitHub. They need the `gh` command-line tool. If you want the full guided path instead, use `/bc-draft-to-ready` ([pipeline.md](pipeline.md)).
- **Start:** `/bc-to-spec`, then `/bc-to-tickets` (both slash command only).
- **What it asks:** `bc-to-tickets` asks nothing. `bc-to-spec` asks you to confirm where the tests will plug into the code, and asks questions first if the conversation left the scope unclear.
- **What you get:** `bc-to-spec` publishes a requirements document as a GitHub issue. `bc-to-tickets` splits a plan or that issue into small issues that each work end to end, published blockers first with the `ready-for-agent` label.
- **Example:** after discussing a CSV export, `/bc-to-spec` opens "PRD: CSV export" (PRD: product requirements document) and `/bc-to-tickets` opens four issues, each linked to the ones it waits on.

### bc-idea-to-draft

- **When:** you have an idea to jot down, lines piling up in your ideas file, or new issues, pull requests or bug reports. The skill sets no schedule.
- **Start:** `/bc-idea-to-draft` to see what is waiting, `/bc-idea-to-draft 42` for one issue, or say "jot this down" or "triage the issues" (old name `/bc-triage` still works).
- **What it asks:** to confirm one list that says where each idea should go, and at most a couple of questions per idea. Design questions are saved for planning.
- **What you get:** each idea checked against the code and past rejections, then filed the way you confirmed: as a draft ready for planning, kept in your ideas file, a question back to the author, rejected with the reason recorded, or handed to a person. To plan a draft, use `/bc-draft-to-ready`. When you are away it files nothing and leaves the list for you. Every comment it posts says it was written by AI.
- **Example:** "jot these down" with three ideas; it proposes `1 draft, 2 keep, 3 drop` with a reason each, you reply `1 draft, 2 draft, 3 drop`, and it files two drafts and one dropped item.

### bc-find-bugs and bc-council-find-bugs

- **When:** the skills set no schedule. Suggested: before a release, and after a large change to one area (use `--since` with the commit before it).
- **Start:** `/bc-find-bugs <area>` or `/bc-council-find-bugs <area>` (slash command only). Options: `--since <commit>`, `--max-repro N` (default 12). Without an area it hunts the whole repository only if the repository is small.
- **What it asks:** which findings to file, after the report. Confirmed bugs are pre-selected.
- **What you get:** a report on a separate branch. **Confirmed** bugs each have a test on that branch that fails for the stated reason. **Suspected** bugs explain why they are not confirmed. It does not fix anything. Filed bugs become planned work items. The council version has several advisors hunt with different focuses and attack each other's candidates before the tests are written.
- **Example:** `/bc-find-bugs src/invoices` reports two confirmed bugs (a rounding error and a lost discount on save) with failing tests, and one suspected race.

### bc-council-audit-security

- **When:** the skill sets no schedule. Suggested: before a first public release, and after changes to login, permissions or input handling.
- **Start:** `/bc-council-audit-security` (slash command only), optionally with a scope and `--max-verify N`. Needs the council setup above.
- **What it asks:** which findings to file, after the report. Confirmed findings are pre-selected.
- **What you get:** a run folder `.security-audit/run-N/` with an architecture note listing the places where input from a less-trusted user or system enters the code (trust boundaries), a coverage record, a findings file whose format is checked by a script, and `REPORT.md`. Advisors hunt the boundaries dealt to them; every candidate is then checked by a fresh reviewer, because advisors agreeing is not proof. For a single-model audit, type `/bc-security-audit`, optionally with a scope; asking for a full audit in words works too.
- **Example:** the audit confirms that a file-upload route lets a signed-in user overwrite another user's file, with the code path from request to file write.

### bc-usability-testing

- **When:** the skill sets no schedule. Suggested: before a release, or after a large change to what users see and click.
- **Start:** `/bc-usability-testing` (slash command only), optionally with a product/build, `--personas a,b`, or `--score <human friction list>`.
- **What it asks:** which reproduced findings to file, after the report.
- **What you get:** a run folder with friction logs and screenshots from fresh persona testers running the real build in a throwaway profile (verified by an app-visible preflight smoke check), independent replay verdicts from another model, a Markdown summary (`report.md`), and by default, a self-contained dark-theme `report.html` with relative `screenshots/` copies, severity/confidence/label badges, unconfirmed and dropped items, and a manual checklist for prompts or global shortcuts the headless lab cannot reach.
- **Example:** `/bc-usability-testing` runs newcomer and reader personas, reproduces a lost note on Save and a focus jump on keyboard favorite, drops an offline-lab image artefact, and opens `report.html` with before/after screenshots.

## When work is ready and you want it built while you are away

### bc-ready-to-done

- **When:** after you have settled the plan and marked work ready for an agent, and you want it built while you are away.
- **Start:** `/bc-ready-to-done` (slash command only). Use `max-iters` to cap the run or `max-parallel=1` to build one item at a time.
- **What it asks:** which queue to drain if both local work items and GitHub issues are ready. It settles any required push permission before the run.
- **What you get:** claimed work built in separate worktrees, checked and independently reviewed before the driver lands it. A question that needs your judgment parks that item rather than stopping the queue.
- **What gets filed:** completed steps and their results go on the work item, or the GitHub issue is closed after its change lands. Items waiting on you record the blocker instead. See the [planning loop guide](pipeline.md#the-two-halves) for details.
- **Example:** after `/bc-draft-to-ready` marks the first item ready, run `/bc-ready-to-done max-parallel=1` to build and review ready work one item at a time.

### bc-continue-work-sequence

- **When:** a project has a saved order of work in `work/sequence.md` (the line) and you want it to go on, for example after a break.
- **Before the first run:** set the project up with `bc-setup-project`, then ask the agent to turn on [Sequence coordination](../../concepts/bc-setup-project/body/MIGRATIONS.md#sequence-coordination) in the mode for one machine or for a shared dashboard. It is a separate choice that setup never makes for you; without it the skill stops. If the project was set up earlier, also have the agent add the [entry rules](../../concepts/bc-setup-project/body/MIGRATIONS.md#indexed-work-entry); without them an agent told to carry on may do the line's tasks without asking. [Write the line](../../concepts/bc-setup-project/body/work-data.md#optional-authored-run) as steps, each with a short ID that you choose.
- **Start:** `/bc-continue-work-sequence` (slash command only). Asking to carry on, plan or drain offers the same run when the project has a line.
- **What it asks:** which steps to run and where to stop, if you haven't said. It shows each saved command for your confirmation first.
- **What you get:** the steps run in order: planning, builds, tasks, investigations and accepted fixes. It stops at the next break, at the last step you agreed to, or at the first step that cannot go on, and saves its place where that is safe.
- **Limits:** a saved council command needs Pi, `pi-subagents` and that council's own pack. If one is missing, the skill names it and stops. It loads saved commands on Pi and Codex only. Complete runs were tried on Pi only, with builds, one council command (a stand-in) and breaks. Planning steps were tried only with a scripted review, and investigations and accepted fixes only up to the saved decision or handoff.
- **Example:** the line stopped at a break, and the step after it has the ID `check`. Run `/bc-continue-work-sequence run it from check to its end`.

## When something starts to hurt or has piled up

### bc-improve-codebase-architecture and bc-council-improve-architecture

- **When:** in a project set up with `bc-setup-project`, agents suggest a review once three or more plans have been committed since the last architecture review, or when the code shows structural trouble (unclear module boundaries, code that is hard to test, repeated bugs in the same place). `bc-diagnosing-bugs` also suggests one when a bug had no good place for a test.
- **Start:** `/bc-improve-codebase-architecture` (slash command only), optionally with an area or problem. `/bc-council-improve-architecture` runs the same review through the council.
- **What it asks:** which candidates to take on. It recommends every strong one, in order, and `all` accepts them. Then it asks questions about each chosen change, one at a time.
- **What you get:** an HTML report you can open in a browser, with one card per candidate: the files involved, the problem, the suggested direction, the benefit, a before-and-after diagram and how strongly it is recommended. It changes no code. The change you choose becomes a planned work item, a rejected one is recorded with your reason so it is not suggested again, and the rest stay in the ideas list. The council version adds how many advisors agreed with each card.
- **Example:** the report suggests merging three thin wrappers around the payment API into one module with a single interface; you pick it, answer five questions, and get a planned work item.

### bc-audit-performance and bc-council-audit-performance

- **When:** the skills set no schedule. Suggested: every few finished plans, or whenever startup, bulk operations or large views start feeling slow.
- **Start:** `/bc-audit-performance` (slash command only), optionally with an area, surface or workload. `/bc-council-audit-performance` runs the same audit through the council.
- **What it asks:** What do you do most, what feels slow, and how much data do you use on a normal day and at most? It proposes a target for each agreed task. If you have no target in mind, it marks its defaults as assumed and carries on. After the report it recommends every strong candidate (`all` accepts them), asks which to take on and discusses what the chosen fixes must preserve.
- **What you get:** by default, a dark-theme HTML report (`docs/research/<date>-performance-review/report.html`, or in `$TMPDIR` without a work layout) for any project type. It measures the agreed tasks on ordinary and largest workloads when the project can run locally, then reads the relevant code and ranks findings against the targets. If it can't measure, it explains why and recommends a way to measure first. Cards distinguish **Measured** from **Structural** evidence and **Structural refactor** from **Hot-path tuning**. The report's coverage table says what wasn't assessed; production-only behavior, live load and real-device testing are outside the audit. It edits no production code.
- **What gets filed:** chosen candidates become `Kind: performance` planned items with three stages: record a repeatable baseline, implement via a sliced refactor or a `bc-optimize-code` loop, and add a `bc-performance-guardrails` check through the project’s existing validation entry point. Record the limit in the project’s existing guardrail home, or `docs/guardrails/README.md` if it has none. If the baseline already meets the target at the largest size, stop and drop the item with that measurement as the reason. The council version adds advisor agreement, caps unresolved trade-offs at Worth exploring, and moves code-refuted premature optimizations to a Dropped section.
- **Example:** on a network service, the audit times browsing a catalog and opening a card with generated data, shows how much of the delay comes from an unconditional wait, and lists separate per-row queries as a risk to verify rather than guessing a speedup.

### bc-audit-tests-and-ci

- **When:** the skill sets no schedule. Suggested: every few finished plans, or when the local checks or CI start to feel slow, keep failing for no real reason, or let a bug reach people.
- **Start:** `/bc-audit-tests-and-ci` (slash command only), optionally with an area, a check or a risk to focus on.
- **What it asks:** where you think the time goes and what you think the checks miss, so it can compare your expectations with what the records show. After the report it recommends every candidate worth doing (`all` accepts them; a check to remove or run less often is picked by name), then asks which bugs must be caught early, how much waiting that is worth, and what later or reduced checking you accept.
- **What you get:** by default, a dark-theme HTML report (`docs/research/<date>-tests-and-ci-review/report.html`, or in the system temp folder without a work layout). It lists every test, local check, CI job and release check with what triggers it and where it runs, its run time from logs (or one timed run when there is no record), flaky tests, and the bugs the checks caught or let through. Each proposal names its evidence and how often to run the check: on every change, before a release, or on demand. Removing a check or running it less often is always your pick, shown with what stops being caught. A new tool is proposed only as a short trial. It ends with a table comparing your expectations, and its own, with what it found. It edits no checks, and a project with no checks is sent to `/bc-setup-project` without a report.
- **What gets filed:** chosen candidates become `Kind: tests` planned items carrying the report, the decision and how to tell whether the change worked. Without a work pipeline it reports your picks and files nothing.
- **Example:** on a project whose full gate takes twelve minutes, the audit finds a slow soak test that has never caught a defect on any change and proposes running it before a release instead, with a quick smoke version on every change.

### bc-work-sync

- **When:** after you change a requirements document or record decisions, or when ideas have piled up unreviewed. At the end of a `/bc-ready-to-done` run, the work index reminds you to run it when ideas have gone 30 days without a review since new ones were added, or 90 days in any case. It treats active items untouched for 60 days as stale.
- **Start:** `/bc-work-sync` (slash command only), optionally with a focus such as a stage or one document. Needs the `bc-setup-project` layout.
- **What it asks:** approval of one plan, plus numbered questions where your documents disagree with each other.
- **What you get:** one plan listing planned work with no work item, finished items not yet moved to done, stale items, work that already landed, and missing stage or blocker lines. Its **Ideas review** gives every idea one verdict: Promote, Already done, Stale, or Keep. It writes nothing until you approve, then commits the approved changes and has them reviewed. Promoted items still need `/bc-draft-to-ready`.
- **Example:** the plan shows a requirement added last week with no work item and an item whose steps are all ticked; you approve both fixes.

### bc-wiki-maintain

- **When:** the skill sets no schedule. Suggested: when the project's agent notes have grown by many log entries since the last pass, or when agents start citing notes that turn out to be wrong or out of date.
- **Start:** `/bc-wiki-maintain .bc-agent` (slash command only); the folder is required.
- **What it asks:** nothing. In a project set up by `bc-setup-project` it reports problems and fixes none of them.
- **What you get:** a health report on the agent's notes folder: broken links, orphan pages and missing search setup. In the older single-folder layout it also moves lasting facts from the log into the right page, and records any log entry that conflicts with a page as an open question instead of choosing one.
- **Example:** the report lists a link to a page that was renamed and a page that nothing links to.

## Across many sessions

### bc-teach

- **When:** you want to learn a subject over many sessions. Each session starts with the review questions that are due, before anything new. A health check of the learning folder runs about every five sessions.
- **Start:** `/bc-teach`, or ask the agent to teach you a subject. Use a separate folder per subject.
- **What it asks:** what you want to learn, then questions you answer from memory.
- **What you get:** lessons pitched just above what you can already do, a review queue whose intervals grow when you answer correctly (2, 4, 9, 20, 45 days, at most 60), a glossary, notes and a record of what you have shown you understand.
- **Example:** in a folder for learning SQL, the first session sets the goal and teaches joins; two days later the session opens with a question on joins before moving on.

## Skills to give every subagent of a role

When an agent hands work to subagents, each subagent starts with a clean context. It does not see your conversation, and in Pi it may not see the installed skills unless you say so. Attaching a skill to a subagent role gives every subagent of that role the same habits.

Skills worth attaching to most roles that read or write code:

| Skill | What it adds to a subagent's work |
|---|---|
| `bc-minimal-solution-ladder` | Before writing code, it checks in order whether the code needs to exist, whether the codebase, the standard library, the platform or an installed dependency already does it, and whether one line would do. Subagents add less code. |
| `bc-codebase-design` | Shared words for module design (module, interface, depth, seam). Subagents spot shallow modules and put tests at the right boundary. |
| `bc-codebase-docs` | Updates the README or docs page that owns a fact in the same change as the code, keeping each fact in one place. |
| `bc-diagnosing-bugs` | A subagent that meets a bug builds a failing command first instead of guessing at a fix. |
| `bc-tdd` | Tests are written first and watched failing before the code that makes them pass. |
| `bc-code-review` | Reviewer subagents report Spec and Standards findings separately, with severities and evidence. |

Skills worth attaching to one role:

| Skill | Role | What it adds |
|---|---|---|
| `bc-research` | researcher | Every claim traced to a primary source (official docs, specifications, source code), with facts, recommendations and open questions kept apart. |
| `bc-design` | anyone changing screens | The project's design rules, and screenshots with a written critique before a visible change counts as done. |
| `bc-plain-language` | anyone writing for people | Documents written so the intended readers can find what they need, understand it and act on it. |

### Pi (pi-subagents)

Agent definitions are Markdown files in `~/.pi/agent/agents/` (yours) or `.pi/agents/` (one project). In the frontmatter (the settings block between `---` lines at the top of the file), `skills` lists the skills the subagent receives, whatever `inheritSkills` says:

```yaml
---
name: worker
description: Implementation subagent
inheritSkills: false
skills: bc-minimal-solution-ladder, bc-codebase-design, bc-tdd, bc-diagnosing-bugs
---
```

To add skills to an agent you did not write, including the built-in ones, set `skills` under `subagents.agentOverrides.<agent>` in `~/.pi/agent/settings.json`:

```json
{
  "subagents": {
    "agentOverrides": {
      "reviewer": { "skills": "bc-code-review, bc-codebase-design" }
    }
  }
}
```

A single `subagent` run can override this with `options: { skill: "bc-research" }`, or turn skills off with `options: { skill: false }`. Source: the pi-subagents [agents documentation](https://github.com/nicobailon/pi-subagents/blob/main/docs/agents.md).

### Claude Code

Subagents are Markdown files in `~/.claude/agents/` (yours) or `.claude/agents/` (one project). The `skills` frontmatter field loads each listed skill's full text into the subagent when it starts:

```yaml
---
name: implementer
description: Implements small, planned changes
skills:
  - bc-minimal-solution-ladder
  - bc-tdd
  - bc-codebase-docs
---
```

Use the skill's name as Claude Code shows it; a skill installed from a plugin has the plugin name in front (`<plugin>:<skill>`). Skills that can only be started by slash command cannot be attached this way; none of the skills in the tables above have that restriction. Source: Claude Code's [subagents documentation](https://code.claude.com/docs/en/sub-agents).

### Codex

Codex custom agents (TOML files in `~/.codex/agents/` or `.codex/agents/`) see every skill the main session sees; there is no field that attaches a skill to one agent. To make a role use a skill, name it in the agent's `developer_instructions` ("Use the bc-tdd skill for every behaviour change"). To keep a skill away from a role, disable it with a `[[skills.config]]` entry (`path` to its `SKILL.md`, `enabled = false`). Source: Codex's [subagents documentation](https://developers.openai.com/codex/subagents).
