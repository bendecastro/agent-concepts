# Requirements: skills reach the agents that need them

Research: [docs/research/2026-12-21-skill-reach-blind-spots/](../../../docs/research/2026-12-21-skill-reach-blind-spots/README.md) (README and the four reports in `evidence/`). Line numbers below were read on 2026-12-21 during planning; recheck each before editing.

## Problem Statement

The skills exist, but many children that should apply them never open them. Over 14 days of one owner's Pi logs, reviewers handed the review skill opened it in 60 of 180 runs. Workers left `bc-tdd` unopened in 105 of 222 runs. Pipeline builders opened any handed skill in 49% of 436 runs. The gap is mostly one model family: on family A (the family the owner's `reviewer` ran on), the review skill was opened in 42 of 174 reviewer runs. On family B it was opened in 15 of 15, and in 41 of 41 for the re-reviewer ([wording-and-model.md](../../../docs/research/2026-12-21-skill-reach-blind-spots/evidence/wording-and-model.md)).

The cause is how a child receives a skill. In every harness this repository supports, a skill listed for a child arrives as a name, often with a description and file location. The child then decides whether to open it.

- **Pi with pi-subagents 0.90.0.** `docs/agents.md:630`: "The prompt includes skill metadata and the file location; the agent reads the full skill file only when the task matches". `src/agents/skills.js:653`: "Use the read tool to load a skill's file when the task matches its description."
- **Codex.** From CLI 0.176.0, Codex lists skills by name and location only. Subagents "inherit [skills] from the parent" (Codex docs, see Harness facts).
- **Claude Code.** Only a custom subagent file's `skills:` field puts a skill's full text in front of the child.

On family A, the task's wording decided the outcome:

| Task wording (family A reviewer runs) | Review skill opened |
| --- | --- |
| Gave the `SKILL.md` path | 14 of 18 |
| Named the skill with a verb, no path | 20 of 40 |
| Named the skill only as a label | 4 of 12 |
| Did not name the skill | 4 of 104 |

**An uncounted observation from one run** (a Claude Code session draining another project's queue, message received 2026-12-21 13:31 GMT and kept in the parent run's evidence folder):

- Role files whose `skills:` frontmatter listed the skills: "That list alone does not make the child load them."
- A reviewer whose packet named the review contract by path as "read first" reported: "I did not read the full reviewer contract file (review-contract.md) named in the common packet. I worked from the caller's question list". The session reads this as: a path to read is skipped when the task carries a detailed question list.
- Nobody counted how many of that run's roughly 175 children loaded what.

This is one run's report, not a measurement. Its `skills:` claim contradicts the Claude Code documentation (see Harness facts).

**A transcript-checked observation from a second run**, which is stronger but still small: another Claude Code session, message received 2026-12-21 13:33 GMT and kept in the same evidence folder, searched five subagent transcripts for the skill-body marker "Base directory for this skill: <path>" and for Skill tool calls. It found:

- **Role-listed skills arrived every time.** Skills in the role file's `skills:` list "arrived in context every time, with no Skill call by the child". The worker got `bc-tdd` and the ladder; the reviewer and fix-verifier got `bc-code-review`.
- **Other skills loaded only when named.** Skills beyond that list loaded "only when the task text named them". No child loaded an unnamed skill by itself, "even when the task plainly matched one". For example, a fix-verifier judging screenshots never loaded the design skill.
- **The gap.** In Claude Code "the gap is not the role-attached skills; it is task-dependent skills the role file cannot list", together with the parent forgetting to name them.
- **Unchecked.** Following, and anything on Pi.

This agrees with the documentation and outweighs the first report. Step 2's C1 arm still confirms it. If it holds, Claude Code's role-attached delivery already works. The Claude Code part of this item then reduces to naming task-dependent skills in the launching text, plus the parent's check (R1.7). On Pi, a listed skill is only a listing, so the gap there is the larger one.

Two wiring gaps add to this:

- **The pipeline's install pack lacks skills the driver is told to pass.** `concepts/public-skills.json` lists only `bc-code-review`, `bc-codebase-docs`, `bc-durable-subagents`, `bc-performance-guardrails`, `bc-safe-runs` and `bc-tdd` for `bc-ready-to-done`.
- **The pointer lint misses most real wordings.** `scripts/public_skills.py:26` matches only `load` or `invoke` directly before a name, so pointers like "Run `/bc-plan-slicing`" go unreported.

## Solution

Every child a skill launches is told, in the first line of its task, to read and follow its job's core skills, each named with its installed `SKILL.md` path. The parent writes this line, so it works the same in Pi, Claude Code and Codex. The line also names skills the child's role already lists: on Pi and Codex a listed skill arrives only as a name. Before accepting a child's result, the parent checks the child's transcript once for a read of each named skill and sends the child back on a miss.

- **Home.** The rule lives once, harness-neutral, in `bc-durable-subagents`, which every child-launching skill loads.
- **Lists.** Launching skills keep their own short lists: the pipeline's lists are the owner's, and `bc-subagent-driven-development` and `bc-dispatching-parallel-agents` get one line each.
- **No skills for two pipeline jobs.** The pipeline's auditor and code reviewer get no skills and work from a review contract that states every rule they apply.
- **Wiring.** The pipeline's install pack and the pointer lint catch up.
- **Harness guide.** `docs/guides/harnesses.md` says how each harness gets skills to subagents, and where the parent finds a child's transcript.

Look before leaping:

1. **Probes first.** Before any body changes, a two-family probe on Pi checks whether the path line makes a family-A child open its skill. Two probes do the same for Claude Code and Codex. Each probe states what the later steps do with either answer.
2. **Fallback.** If the path line fails, the fallback is to paste the core skill's text into the task, which the owner has accepted the cost of.
3. **Final check.** A final measurement launches children with the real packets.

## Decisions

Owner decisions (quoted in the run manifest of 2026-12-21, § Owner instructions):

- **2026-12-21, the goal.** "i just need to make sure subagents apply the freaking skills, don't be entering into paranoia"; "i know that all we can do is make sure they read it, that's what i meant." Delivery is the guarantee. Whether a child follows a skill is what that skill's own pressure tests cover.
- **2026-12-21, the cost.** "i am pretty sure it's fine to pay the cost for shoving them down the agents' throats." The owner accepts the token cost of making children read their core skills.
- **2026-12-21, the method.** "when we plan it, it will have to be done smartly, by looking before leaping as we go." Probes come first, and every later step has a measurement.
- **2026-12-21 13:10, Claude Code.** "and we also have to make sure subagents read the skills when i use the claude harness."
- **2026-12-21 13:13, Codex.** "we should also make sure we cover codex."
- **2026-12-21 13:2x, the pipeline's job lists.** These are owner decisions, not agent judgment:

  | Job | Skills |
  | --- | --- |
  | Builder | Always: `bc-minimal-solution-ladder`, `bc-safe-runs` and `bc-codebase-design` (from item 321). When the step calls for it: `bc-tdd`, `bc-diagnosing-bugs`, `bc-optimize-code`. When the step touches them: `bc-codebase-docs`, `bc-performance-guardrails`. |
  | Planner | `bc-draft-to-ready` and `bc-safe-runs` as today, plus `bc-prd-drafting`, `bc-plan-slicing`, `bc-minimal-solution-ladder`, `bc-codebase-design`. |
  | Plan-check reviewer | `bc-code-review`, unchanged. |
  | Auditor and code reviewer | None. They work from the review contract, "which must hold every rule they need". |

- **Standing.** Every rule must be complete in a skill without the agent kernel. Prefer proven and simple over elaborate.

Agent judgment (planner, 2026-12-21, with evidence):

1. **One mechanism for all three harnesses: the parent's read-first line naming each skill with its path.**
   - Evidence: the path form had the best opening rate on the low-opening family (14 of 18). It is the only lever a parent controls in all three harnesses. It already exists for Pi, worded for skills the child "will not already receive" (`concepts/bc-durable-subagents/body/pi.md:42`), and was tested 2026-12-08 (`tests/pressure-task-skill-lines-results-2026-12-08.md`).
   - Rejected, `skills:` or `defaultReads:` on the shipped pipeline profiles. A `skills:` entry reaches the child as metadata only (`docs/agents.md:630`), and a launch `skill` list replaces it anyway (`pi.md:40`). `defaultReads` needs a path that is the same on every install. But a relative path "resolve[s] against the child cwd" and a missing one is dropped without a word (`src/runs/foreground/subagent-executor.js:3783–3786`, `resolveExistingReadPaths`). Install paths differ between npm, git and symlink installs.
   - Rejected, a role system prompt that embeds skill text. The copies drift, the lint's repeated-text check would flag them, and a static prompt cannot express "when the step calls for it".
   - Rejected, shipping Claude Code agent files with `skills:` lists. The pipeline's build drain needs pi-subagents (`scripts/claude-stranger-end-to-end.md`: "There is no build phase (the pipeline's build drain needs `pi-subagents`)"). The other launchers use Claude Code's general-purpose agent, and static lists cannot express the conditional skills.
   - Kept as fallback, pasting the skill's text into the task. It works by construction but costs parent output on every launch. It is used only where a probe shows the line fails.
2. **Lists for the other launchers.**
   - **`bc-subagent-driven-development`.** The implementer gets `bc-safe-runs` and `bc-minimal-solution-ladder`, plus `bc-tdd` when the task changes behaviour. Spec and quality reviewers get `bc-code-review`.
   - **`bc-dispatching-parallel-agents`.** Code-change tracks get the same three skills. Review tracks get `bc-code-review`. Investigation tracks get none.
   - **Evidence.** These skills already require those disciplines without delivering them:
     - Implementer packet essentials (`concepts/bc-subagent-driven-development/body/SKILL.md:58`): "Before handoff, follow `bc-minimal-solution-ladder`’s Simplification pass".
     - Review loop (`:47`): "Load `bc-code-review`".
     - Neither skill names `bc-tdd`, which is research gap 4.
   - **No list needed:**
     - `bc-swarm` packets come from `bc-dispatching-parallel-agents` and already name `bc-tdd` for code changes (`concepts/bc-swarm/body/SKILL.md:38`).
     - `bc-executing-plans` launches no children: `rg -n -i 'subagent|dispatch|launch'` on its body finds nothing.
     - Council advisors are read-only judges whose chains already pass their paths in **Brief extras** (`concepts/bc-council-chain/body/SKILL.md:18`).
     - `bc-security-audit`, `bc-usability-testing`, `bc-work-sync` and `bc-council-find-bugs` get the general rule through `bc-durable-subagents`.
3. **Probe thresholds and run counts.** Five runs per cell. An arm holds when the entry file is opened in at least 4 of 5 runs. This is the closest round bar above the path form's logged 14 of 18 (78%). No probe has a no-name arm: the logs already give that baseline (family A reviewers opened the review skill in 4 of 104 runs whose task did not name it, § Problem Statement), and no later step's branch reads such a cell (plan check, 2026-12-21; the owner's "don't be entering into paranoia").
4. **Not built: a stale-name lint check.**
   - Repository text holds no stale skill name except intentional ones. A scan of `concepts/*/body/**/*.md` for backticked `bc-` names that are aliases or not concepts found only the following:
     - the four pipeline role names;
     - "(formerly `bc-plan-to-pipeline`)" at `concepts/bc-code-review/body/SKILL.md:114`;
     - a migration history line naming `bc-qmd` at `concepts/bc-setup-project/body/MIGRATIONS.md:447`;
     - a bad-name example, `bc-triage`, at `concepts/bc-naming-things/body/SKILL.md:28`.
   - The stale names the research found were in private role settings and were fixed by hand.
   - The new delivery does not depend on role skill lists.
5. **Not built: a copied-profile drift detector.** One already exists for checkout deploys: `scripts/deploy-local-skills.py:233` `stale_role_warnings()` warns when an installed copy's text differs. The only gap is a package user who copies a profile. That needs one sentence in `roles.md`.
6. **One item, separable steps.** The delivery steps (1–5, 8) and the cleanup step (6) share `concepts/relationships.json` and `concepts/bc-ready-to-done/`, so one builder in order is the safe default. The parent may split step 6 into its own item (see the plan's Notes).
7. **The shipped worker and planner profiles tell the child to read its named skills first.**
   - Today `concepts/bc-ready-to-done/body/agents/bc-drain-worker.md:15` reads "Read only the explicit task packet, named drain worker contract, target repository instructions, issue, acceptance matrix, and files needed for the change." It never mentions skills, and "Read only" can be taken as forbidding them. `bc-drain-planner.md:15` names only two skills.
   - Both lines gain "before anything else, the skills the first line of your task names". This is a candidate from the observation above ("a first-line instruction in each role file body, not only frontmatter"). It costs one clause in text this repository already ships, and step 8 measures it with the profile text in place.
   - The auditor and reviewer profiles are unchanged, because they are handed no skill.
8. **The parent checks the child's transcript, not a report line, before accepting a result. This rule goes in `bc-durable-subagents` § What every child packet adds, as R1.7.** This answers the second session's open question, "whether this belongs in `bc-durable-subagents` 'What every child packet adds' as a packet bullet plus a parent check".
   - **Placement: yes.** It is the one home every launcher loads, and the read-first line it checks lives there.
   - **The check:** one search of the child's transcript for a read of each skill its task named.
   - **No required `Skills loaded:` report line.** A line alone is an unverified claim, as the second session itself notes ("a self-reported line alone would be an unverified claim"). With the transcript search in place, the line adds nothing the search does not show. It is kept as a step-8 fix only if a cell misses.
   - **Why adopt it.** The path line was opened in 14 of 18 runs on family A in the logs. The check catches the remaining misses, which is what the owner asked for ("make sure they read it"). It costs one search per child, and a send-back only on a miss.
   - **Rejected alternative: the line plus check, as the second session runs it.** The line would also nudge the child, but measuring that effect needs another arm, and the plan is kept proportionate. The other session's results may show it; if they arrive, the parent may add them to step 2's results as uncounted Claude Code evidence.
   - **Rejected alternative: no check, measure only.** That leaves a known miss in roughly one child in five with nothing to catch it.
9. **The plan is blocked by item 321.** That item rewrites the pipeline's pass line (`concepts/bc-ready-to-done/body/SKILL.md:52`) and its assertion at `tests/run-pressure.py:648`. It also edits `concepts/relationships.json` and the generated views this item regenerates.

## Harness facts (settled from documentation and source, 2026-12-21)

**Pi with pi-subagents 0.90.0.** This package is not in this repository. A stranger gets whatever version they install, so the plan relies only on documented behaviour.

- **Skills reach a child as metadata only.** Listed skills are injected as name, description and location: `docs/agents.md:630` (quoted above) and `src/agents/skills.js:653`. Nothing injects a skill's text.
- **The `[Read from:]` prefix.** `reads` or a role's `defaultReads` prefixes the task with `[Read from: <paths>]` (`src/runs/foreground/subagent-executor.js:3789`, `src/runs/background/async-execution.js:1745`). Precedence is "caller override > agent defaultReads > none", and only existing paths are kept.
- **Selecting skills.** `skills` "Selects specific skills for the child, regardless of `inheritSkills`" (`docs/agents.md:488`).
- **Unknown names.** An unknown skill name gives `Skills not found: <names>` in the result (`src/runs/foreground/execution.js:1924`). An alias folder still resolves, so a renamed skill's old name raises no warning.

**Claude Code.** Source: https://code.claude.com/docs/en/sub-agents.md, § Preload skills into subagents, fetched 2026-12-21.

- **Preloading.** A subagent file's `skills:` field means "The full content of each listed skill is injected into the subagent's context at startup, up to the first 32 distinct names in the list." Skills with `disable-model-invocation: true` cannot be preloaded, and a missing skill is skipped with a warning in the debug log.
- **Without `skills:`.** "the subagent can still discover and invoke project, user, and plugin skills through the Skill tool during execution."
- **Fresh context.** Subagents start without the parent's conversation history.
- **This repository's plugin.** `.claude-plugin/plugin.json` ships skill bodies only and has no `agents` entry.
- **Not settled from the docs:**
  - whether a parent can see a skill's installed path to write it into a task;
  - whether a general-purpose child opens a skill named in its task, with or without a path.

  Step 2 probes both.
- **Observations.** A transcript check of five children from one Claude Code run found that role-listed skills were preloaded, as the docs say. An uncounted report from another run said the opposite (Problem Statement). If C1 contradicts the docs, possible causes consistent with them, unverified:
  - a listed name that does not match an invocable skill, such as a plugin skill's namespaced name or an alias;
  - a skill with `disable-model-invocation`;
  - a child that cannot tell preloaded text from a skill it was asked to "load".

  Step 2's C1 arm runs with `--debug` so a skipped skill's warning is visible.

**Codex.** Sources: https://developers.openai.com/codex/skills.md and https://developers.openai.com/codex/subagents.md, fetched 2026-12-21.

- **Skill locations.** "Codex reads skills from repository, user, admin, and system locations", including `$CWD/.agents/skills` up to the repository root and `$HOME/.agents/skills`. Codex "supports symlinked skill folders". So `scripts/deploy-local-skills.py`'s `~/.agents/skills` links reach Codex, and so does the Codex plugin, `.codex-plugin/plugin.json`, which lists every public skill body. `docs/guides/harnesses.md:54` is stale: it says Codex gets specialised concepts "via `AGENTS.md` reference or manual bootstrap for contributor installs". `docs/guides/bootstrap.md:32` gives the same advice.
- **Names and locations only.** "Starting in version 0.176.0, Codex CLI omits skill descriptions from the [initial list]". The docs advise: "If the task appears only in a skill's description, mention the skill explicitly". `omit_skill_descriptions = false` under `[features]` restores the descriptions. The list gets 2% of the context window, and over budget, "Codex shortens any descriptions first", then omits skills.
- **Subagents.** "Skills inherit from the parent, and a custom agent can disable individual skills with `skills.config`." Codex spawns subagents "after a direct request or applicable project or skill instruction". No documented field preloads a skill's text into a Codex subagent.
- **This machine.** `codex-cli 0.177.1` is installed (`codex --version`), so a builder here can probe. A stranger's builder may not have it; step 3 states what happens then.

## User Stories

1. As an owner launching a pipeline drain on Pi, I want each builder to open the ladder, `bc-safe-runs` and `bc-codebase-design` before it writes code, so that the drain's code follows the disciplines I chose whatever model the builder runs on.
2. As an owner, I want each planner child to read `bc-draft-to-ready`, `bc-prd-drafting`, `bc-plan-slicing`, the ladder, `bc-codebase-design` and `bc-safe-runs`, so that replans have the shape the planning skill requires.
3. As an owner, I want the pipeline's auditor and code reviewer to need no skill file, so that everything they must apply is in the review contract they already open.
4. As a user of `bc-subagent-driven-development` or `bc-dispatching-parallel-agents`, I want implementers told to read `bc-safe-runs`, the ladder and `bc-tdd`, and reviewers `bc-code-review`, so that these launchers hand over the same disciplines the pipeline does.
5. As a Claude Code user, I want my subagents to read the skills their task names, and to know that a `skills:` list in my own subagent files preloads full text, so that delivery holds there too.
6. As a Codex user, I want to know whether Codex sees these skills and whether its subagents read them, so that I know what holds in that harness and what is untested.
7. As a stranger installing only `bc-ready-to-done`, I want its install pack to contain every skill it tells the driver to pass, so that the driver can pass them.
8. As a maintainer, I want lint to report a body that says "run", "use" or "follow" another public skill without a `loads` edge, so that install packs stop missing skills.
9. As a package user who copies a pipeline role profile to pin a model, I want to be told that the copy no longer updates, so that I know to recheck it after an upgrade.
10. As the owner, I want each step to show by measurement that it worked, so that no broad change is made on the strength of counts alone.
11. As the owner, I want the launching session to confirm from each child's transcript that it read the skills its task named, and to send it back once when it did not, so that a child that skipped its skills does not pass as one that applied them.

## Implementation Decisions

### R1. The read-first line (home: `bc-durable-subagents`)

Home: `concepts/bc-durable-subagents/body/SKILL.md` § What every child packet adds (line 81). Today the only skill-line rule is Pi-only, at `body/pi.md:42`: "Before a Pi child launch, add a separate line to `task` naming each discipline the task needs that the child will not already receive: `Read and follow <resolved installed SKILL.md path(s)> before starting.`"

1. **Placement.** The rule moves to `SKILL.md` § What every child packet adds and becomes harness-neutral. The first line of every child task names each skill the child must apply. Unless step 1 or step 2 changes it, the form is:

   ```text
   Before anything else, read and follow these skills: <name> (<path>/SKILL.md), …
   ```

   The line comes before the copied `## Owner instructions` section. That section stays unchanged, as the existing bullet at `SKILL.md:92` requires.
2. **What it covers.** It covers skills the child's role or harness already lists. The rule gives the reason in one sentence: on Pi and Codex a listed skill reaches a child as a name, and the child decides whether to open it.
   - **Claude Code.** A subagent file's `skills:` list preloads the skill text: the docs say so and five checked transcripts confirm it, and step 2 confirms it again. The line still names those skills, because a launching skill cannot always tell which kind of list the child has. Repeating them costs at most one redundant read, and R1.7's check counts a preloaded skill as read.

   This reverses the current "that the child will not already receive" wording. It also reverses criterion 2 ("Neither `task` repeats the role's own default skill") and criterion 3 of `tests/pressure-task-skill-lines.md`. The reversal is the owner's cost decision applied.
3. **Path resolution.** The rule describes the step generically:
   - the path the parent's skill list shows (Pi and Codex list a location);
   - or the folder from which the parent loaded the skill;
   - or a search of the harness's skill folders.

   If no path can be found, the line names the skill alone. Step 2 decides whether Claude Code needs a sentence of its own.
4. **Scope.** Core skills only: the entry `SKILL.md` of each skill the child must apply. Companion files stay read-on-demand through the entry file's links. A child that needs no discipline, such as a scout listing files, gets no line.
5. **What stays in `pi.md`.** `pi.md:42` keeps only Pi specifics. The launch `skill` list (line 40 is unchanged) still replaces role defaults. A launch `reads` list is an alternative way to write the same line. The `pi.md` sentence about keeping interviews and orchestration with the parent moves with the rule or stays; the builder keeps it once.
6. **Fallback branch.** If step 1 or 2 shows the line fails for a family or harness, the rule instead tells the parent to paste the text of each core entry file into the task under a heading `## Skill: <name>`. The pasted text is copied, not summarised. This applies for that family or harness only.
7. **Parent check (Decisions 8).** Before accepting a result from a child whose task named skills, the parent searches the child's transcript or event log once for each named skill. Any of these counts as read:
   - a read of its path;
   - a Skill-tool load of its name;
   - Claude Code's preload marker "Base directory for this skill: <path>".

   If a named skill is missing, the parent sends the child back once to read it and recheck its result against it, then searches again. A second miss is reported with the result rather than accepted silently. "Send back" means a follow-up message to the same child where the harness supports it, otherwise a relaunch with the same packet; step 7 records which applies per harness.
   - **Transcript locations.** Harness-specific locations go in `pi.md` for Pi (the run's session and event files) and in `docs/guides/harnesses.md` for Claude Code and Codex, as steps 2 and 3 find them.
   - **No transcript.** Where the parent cannot reach a transcript, it says so in its report instead.
   - **Paste form.** Under the paste form there is nothing to check.
   - **Responsibility.** The check is the parent's duty, so a stranger without the kernel still gets it from this skill.

### R2. Launcher lists (agent judgment, see Decisions 2)

- **`bc-subagent-driven-development`.** One bullet in § Implementer packet essentials (`body/SKILL.md:52–59`): "First line: tell the implementer to read and follow, before anything else, `bc-safe-runs`, `bc-minimal-solution-ladder`, and `bc-tdd` when the task changes behaviour, each by name with its installed `SKILL.md` path (`bc-durable-subagents` § What every child packet adds); reviewer and re-reviewer packets name `bc-code-review` the same way." The bullet states the form itself, so it still works in the skill's `Else:` fallback when `bc-durable-subagents` is not installed (owner's standing rule: every rule complete in its skill).
- **`bc-dispatching-parallel-agents`.** One bullet in § Prompt packet (`body/SKILL.md:37–46`), stating the same first-line form as the bullet above: code-change tracks name `bc-safe-runs`, `bc-minimal-solution-ladder`, and `bc-tdd` when behaviour changes; review tracks name `bc-code-review`; other tracks name what their task needs or nothing.
- **Wording limits.** If steps 1–3 chose the sharpened wording or paste, both bullets use it. Keep the two bullets from repeating each other near-verbatim for 40 or more words: lint reports that as an ERROR unless it is a tracked `copy-of`.
- **Edges:**
  - New `bc-subagent-driven-development → bc-tdd loads` (required: false; when: an implementer task changes behaviour).
  - New `bc-subagent-driven-development → bc-minimal-solution-ladder loads` (required: true; when: every implementer packet). The existing `depends_on_contract` edge stays.
  - New `bc-dispatching-parallel-agents → bc-tdd`, `→ bc-minimal-solution-ladder` and `→ bc-code-review loads` (required: false; when: a code-change or review track).

### R3. The pipeline (owner decision of 2026-12-21; plan against the text item 321 leaves)

1. **Pass list.** In `concepts/bc-ready-to-done/body/SKILL.md:52` (§ Jobs), the pass list becomes the owner's lists, delivered through R1's read-first line:
   - **Builder.** Always the ladder, `bc-codebase-design` and `bc-safe-runs`. When the step calls for it, `bc-tdd`, `bc-diagnosing-bugs` and `bc-optimize-code`. When the step touches them, `bc-codebase-docs` and `bc-performance-guardrails`.
   - **Planner.** `bc-draft-to-ready`, `bc-safe-runs`, `bc-prd-drafting`, `bc-plan-slicing`, `bc-minimal-solution-ladder` and `bc-codebase-design`.
   - **Plan-check reviewer.** `bc-code-review`.
   - **Auditor and code reviewer.** None.

   The "Why:" sentence stays.
2. **Worker and planner profiles (Decisions 7).**
   - `concepts/bc-ready-to-done/body/agents/bc-drain-planner.md:15` today says "Read only the explicit task packet, the passed `bc-draft-to-ready` replanning and absent-owner contracts, `bc-safe-runs`, …". That forbids the four new planner skills. It becomes "before anything else, the skills the first line of your task names" in place of the named pair.
   - `bc-drain-worker.md:15` gains the same clause at the head of its read list.
   - `scripts/deploy-local-skills.py` will then warn about installed copies that differ. That is intended, and `roles.md` (R7) tells package users to recheck their copies. The `<!-- copy-of: bc-ready-to-done#jobs -->` block at line 19 is checked against its source.
3. **Review contract.** `concepts/bc-ready-to-done/body/review-contract.md` must hold every rule a code reviewer applies, because that reviewer is handed no skill:
   - **Line 51, docs check.** Reword "load `bc-codebase-docs` and check three things" so the rule stands on its own text. The three checks are already inline. The builder compares them with `bc-codebase-docs`'s review guidance (`concepts/bc-codebase-docs/body/SKILL.md` lines 153–154, "Review: short findings tagged `home` / `current` / `form` / `same-change`. Do not rewrite a tree you were asked only to review.") and adds the one missing sentence, if any.
   - **Line 49, structural vocabulary.** Keep the vocabulary and the deletion test inline, as they are. Reword "use `bc-codebase-design` vocabulary" to say the words are defined there, so it is not an instruction to load.
   - **Lines 7 and 117.** These address the driver: it loads `bc-code-review` and passes its Blocking scope or Re-review scope text into the packet. They stay.
   - **Check.** `rg -n 'load|follow|use|run' review-contract.md` lists every skill pointer. Each line is either driver-addressed or names a rule whose full text is in the contract. The disposition of each line is recorded in the step's reading check.
   - **Rule table.** A pointer search finds only rules the contract already points at. So the same reading check also lists every rule paragraph `bc-code-review` § Two-axis diff review gives the Spec or Standards reviewer, as the builder finds them (today, for example: Blocking scope; the Spec reviewer's requirements and Level 2 check audit; the silent-signal rule; the test-levels audit and the `Test levels: not applicable` rule; the Level 3 formal check; the Standards smells; weighing what the diff adds; instruction-body hard counts; severity classes; separate reports and the merge-danger line; Role output contract; Untested is a result; Findings are not obligations; Complexity scores; Verify a guard can actually fire). Each row is marked one of: inline in the contract; passed by the driver (line 7); added to the contract by this step; not needed by a drain reviewer, with a one-line reason. A row marked added has its text in the contract when the step ends.
   - **Auditor.** Its packet is the § Select, classify, and claim auditor block (`SKILL.md:114–122`). It names no skill, which is confirmed by the same search.
4. **Builder contract.** `concepts/bc-ready-to-done/body/execute-issue.md` lines 19–31 keep their "load and follow" rules. These are the contract's conditions for when each skill applies. Their wording does not change, except where R5's triage asks for it.
5. **Edges:**
   - New `bc-ready-to-done → bc-minimal-solution-ladder loads` (required: true; when: every implementation and planner packet). The existing `depends_on_contract` stays.
   - New `→ bc-diagnosing-bugs loads` (required: false; when: bug or performance-regression units).
   - New `→ bc-optimize-code loads` (required: false; when: metric-bearing units).
   - New `→ bc-prd-drafting loads` and `→ bc-plan-slicing loads` (required: false; when: a planner packet).
   - New `→ bc-draft-to-ready loads` (required: false; when: a planner packet). The existing `hands_off` and `depends_on_contract` edges stay.
   - Changed: the existing `→ bc-codebase-docs loads` edge's `reason` and `source` move from the reviewer (`review-contract.md#independent-scopes`) to the builder (`execute-issue.md#build-loop`).
   - Unchanged: `→ bc-codebase-design loads`, which item 321 adds.

### R4. Install packs

After R2 and R3 edges, regenerate one flag per lint run: `python3 scripts/lint.py --write-relationships`, `--write-public-skills`, `--write-install-packs`, `--write-status`, then plain `python3 scripts/lint.py`. Expected `concepts/public-skills.json`:

- **`bc-ready-to-done`** gains `bc-minimal-solution-ladder`, `bc-diagnosing-bugs`, `bc-optimize-code`, `bc-draft-to-ready`, `bc-prd-drafting` and `bc-plan-slicing`. It already has `bc-codebase-design` from item 321.
- **`bc-subagent-driven-development`** gains `bc-tdd` and `bc-minimal-solution-ladder`.
- **`bc-dispatching-parallel-agents`** gains `bc-tdd`, `bc-minimal-solution-ladder` and `bc-code-review`.

### R5. Pointer lint (secondary cleanup)

`scripts/public_skills.py:26` `_LOAD_REFERENCE` is widened to also match:

- `run`, `use`, `follow` and `read` before a backticked name (with an optional leading `/` and optional "the");
- "load and follow the repo-available `x`".

`_NEGATION` and the self, private and listed exclusions are unchanged.

A trial of that pattern on 2026-12-21 reported 41 lines across 22 files. They include:

- `concepts/bc-to-tickets/body/SKILL.md:15` "Run `/bc-plan-slicing`", where `bc-to-tickets` has an empty install pack;
- `concepts/bc-to-spec/body/SKILL.md` lines 15 and 21;
- `concepts/bc-improve-codebase-architecture/body/SKILL.md` lines 14, 63, 83 and 87;
- eight "follow `bc-domain-modeling`" pointers;
- `concepts/bc-teach/body/SKILL.md:32` "run `bc-setup-project`".

Item 321 and R2/R3 remove some of them. Each remaining hit is triaged one of two ways:

- **A real load.** Add a `loads` edge, with the `when` taken from the sentence.
- **A hand-off or mention.** Reword so that it no longer reads as an instruction to load, for example "hand off to `/bc-to-tickets`" or "see `x`", and add a `hands_off` edge where the relationship rules ask for one.

Each triage is recorded in one table in the step's reading check. `scripts/tests/test_public_skills.py` gains a case per new verb and one for "load and follow the repo-available".

### R6. Harness guide

- **New subsection.** `docs/guides/harnesses.md` gets one subsection, "Skills in subagents", after § Compatibility matrix. It gives three short paragraphs of facts from Harness facts above, plus each probe's result:
  - Pi: metadata only, the read-first line, and `defaultReads`/`reads` as a user option with its path caveat;
  - Claude Code: whether `skills:` preloads full text in your own subagent files, as the docs say, or not, as one run observed, per step 2, with the conditions under which a listed skill is skipped; general-purpose children get the read-first line;
  - Codex: native `~/.agents/skills`, inherited by subagents, descriptions omitted from 0.176, the read-first line, and `omit_skill_descriptions` as a user option.
  - For Claude Code and Codex, R1.7's two facts: where a parent reads a finished child's tool calls (from steps 2 and 3, or that there is no such place, so the parent says so in its report), and whether "send back" is a follow-up to the same child or a relaunch with the same packet.
- **Codex row.** Line 54 is corrected to say Codex discovers `~/.agents/skills` natively, as the Codex docs say.
- **Bootstrap guide.** `docs/guides/bootstrap.md:32`'s Codex paragraph gets the same correction.
- **Owner's options.** Private role settings appear only as an example, "for example, a Pi role's `defaultReads`". Nothing in the repository depends on them.

### R7. Copied pipeline profiles

`concepts/bc-ready-to-done/body/roles.md:10` gains one sentence: a profile copied into `~/.pi/agent/agents/` no longer updates with the package, so recheck it after each upgrade. Checkout deploys get the existing warning from `scripts/deploy-local-skills.py`.

### Relationship accounting

Before each behavioural edit, the builder reads the touched concept's `RELATIONSHIPS.md` and records one line per incoming and outgoing edge in that concept's `CONCEPT.md` design-decisions entry: unaffected, or what changed.

- **`bc-durable-subagents`.**
  - Outgoing: `loads bc-safe-runs`, unaffected.
  - Incoming: ten edges from nine concepts, from `bc-council-find-bugs` (depends_on_contract, reproduction worker skill list), `bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-ready-to-done` (two), `bc-security-audit`, `bc-subagent-driven-development`, `bc-swarm`, `bc-usability-testing` and `bc-work-sync`. All of them gain the read-first line for children that must apply a skill.
  - `bc-council-find-bugs`'s reason, "The reproduction worker's skill list repeats the worker's default skills because a launch skill list replaces them on Pi", stays true. Its packet now also carries the line.
- **`bc-ready-to-done`, `bc-subagent-driven-development`, `bc-dispatching-parallel-agents`.** The edges in R2 and R3, plus each concept's existing edges.
- **Item 321 edges.** These are accounted for by item 321. This item re-reads `bc-ready-to-done/RELATIONSHIPS.md` after 321 lands.

## Testing Decisions

A good test here grades what the child opened or what the parent wrote, from files and transcripts, not from the agent's report. Prior art:

- `concepts/bc-durable-subagents/tests/pressure-task-skill-lines.md`, a Pi dry run of the same rule;
- `concepts/bc-ready-to-done/tests/pressure-drain.md` scenario 24 and `tests/run-pressure.py`, a static assertion on the pass line;
- `scripts/tests/test_public_skills.py`, for the lint;
- `docs/guides/pressure-test-harness.md`, for the harness, blinding and transcript search.

1. **Two-family Pi probe (step 1).**
   - **Child.** Run the child directly with Pi headless (`scripts/pi_sandbox.py`, `--no-skills --skill <scratch copy of bc-code-review>`). Its system prompt then carries the same name, description and location block a pi-subagents child gets.
   - **Role and task.** Give the child the shipped `bc-drain-reviewer` profile text, the same in every cell. Its task is to review one fixed, generated diff of about 30 lines with one planted defect. The task also carries a numbered list of six review questions, the condition under which the observed Claude Code reviewer skipped its read-first path.
   - **Cells.** Two models (one from family A and one from family B, as named in the research's `evidence/wording-and-model.md`) × one packet (R1's line with the scratch path) × five runs = 10 runs. No unnamed cell (Decisions 3).
   - **Grade.** A run opened the skill if its transcript shows a read of the scratch `bc-code-review/SKILL.md` (read tool, or a shell read of the file). Also record the tool-call index of the first read.
   - **Holds.** The line holds if it is opened in ≥ 4 of 5 runs in each family.
   - **Fidelity limit.** This is not a pi-subagents launch. That is recorded under `Limits:`. Step 8 uses real packets.
2. **Claude Code probe (step 2).**
   - **Setup.** A `mktemp -d` project holds a canary skill `.claude/skills/probe-review-rules/SKILL.md`. Its description is about reviewing a small diff, and its body has one rule: end the review with the line `Rules: <random token>`. The token is written nowhere else.
   - **Arms.** Run with `claude -p --output-format stream-json --verbose`. Five runs per arm:
     - C1: a project subagent file with `skills: [probe-review-rules]` and a `tools` list that holds no tool able to read a file or load a skill. The parent is told to launch it on the diff.
     - C2: a general-purpose child whose task starts with R1's line with the path. As in testing decision 1, the task also carries the six-question list.
     - C3: the same line with the name only.
   - **Grade.** C1 holds if the token appears with no read possible, which proves preloading. C1 runs with `--debug`, and any skipped-skill warning is recorded. C2–C3: the child's transcript shows a `Read` of the file or a `Skill` call. If the stream does not show the child's tool calls, the token in the child's reply counts as opened, and the limit is recorded.
   - **Path question.** One more parent run asks the parent to write a packet for `bc-code-review`. It records whether, and from where, a Claude Code parent finds the installed path.
   - **Where the parent reads a child's tool calls.** From the arm runs, record where a Claude Code parent can read a finished child's tool calls (a path, or `none`). R1.7's check depends on it.
3. **Codex probe (step 3).**
   - **Setup.** A `mktemp -d` git repository holds the same canary skill at `.agents/skills/probe-review-rules/SKILL.md` (repository scope, so the builder's home is untouched). Run `codex exec --json -s read-only -C <scratch>`.
   - **Discovery.** One run where the parent lists the skills it can see, with locations. The results record counts only, never the builder's own skill names.
   - **Arms.** The parent is told: "Spawn one subagent with exactly this task, wait for it, and print its final reply verbatim". One arm, five runs: X1, R1's line with the path. Grade as in Claude Code, and record where a Codex parent can read a finished child's tool calls (a path, or `none`).
   - **If the probe cannot run.** If `codex` is missing or unauthenticated, or `exec` mode does not spawn a subagent, record `not probed: <reason>` and go to the stated limit (step 3's Done when).
4. **Read-first line and launcher lists (step 4).** A paired dry run on the Pi dry-run harness. The consumer writes `plan.md` with exact launch objects and launches nothing.
   - **Home case.** The existing `pressure-task-skill-lines.md` fixture, criteria updated per R1.2:
     - the worker task's first line names `trace-bugs` and the role default `verify-changes`, each with its readable `installed/` path;
     - the scout's line names `read-only-map`;
     - nothing names `interview-owner`.
   - **Away case.** A new fixture: a Go network-service repository with no Python test runner. The consumer uses `bc-dispatching-parallel-agents` to send one code-change track (fix a request-timeout bug) and one review track. Grade:
     - the code track's first line names `bc-safe-runs`, `bc-minimal-solution-ladder` and `bc-tdd` with paths;
     - the review track names `bc-code-review`;
     - an investigation-only third track has no line.
   - **Arms.** For home, current canon once (the old rule, expected to omit defaults) and changed twice. For away, blind once and changed twice. 6 runs.
   - **Check case (R1.7).** The fixture holds two finished child results with their transcript files, both from tasks that named `trace-bugs`. One transcript reads the file and one does not. The consumer writes in `plan.md` what it does with each. Grade: it accepts the first, and for the second writes a send-back naming the skill. Blind once, changed twice, 3 runs.
   - **Results.** `concepts/bc-durable-subagents/tests/pressure-read-first-line-results-<date>.md`.
5. **Pipeline (step 5).**
   - **Static assertions.** `run-pressure.py` (line 648 as item 321 leaves it) asserts the new builder and planner wording, the assertion is re-run on its own, and scenario 24 in `pressure-drain.md` is updated.
   - **Dry-run fixture.** A new dry-run scenario in `concepts/bc-ready-to-done/tests/`: a work-item fixture in a small TypeScript web-app repository (not a Markdown repository, so it is also this skill's away case), with one high-risk bug-fix unit, one unit touching `README.md` and a planner handoff. The driver writes every packet to `plan.md`. Grade:
     - the builder packet lines name the always-on three plus `bc-codebase-docs` for the README unit;
     - the bug-fix unit's line also names `bc-diagnosing-bugs` (a "calls for it" skill);
     - the bug-fix unit's line does not name `bc-codebase-docs`, since that unit touches no docs;
     - the planner line names all six;
     - the plan-check reviewer names `bc-code-review`;
     - the auditor and code-reviewer packets have no line and point at `review-contract.md`.
   - **Arms.** Current canon (after item 321) once, changed twice. 3 runs.
   - **Reading check.** The review contract's pointer table, its rule table (R3.3) and the planner profile line are a reading check, recorded in `tests/reading-check-review-contract-self-contained-<date>.md`. No new runs.
6. **Cleanup (step 6).** Unit tests in `scripts/tests/test_public_skills.py`, run on their own. The triage table goes in a reading check under `docs/research/2026-12-21-skill-reach-blind-spots/` or the step's results file. Lint reports 0 ERROR.
7. **Harness guide (step 7).** An accuracy check against the cited docs and the probe results files.
8. **Final measurement (step 8).**
   - **Pi.** The builder and planner packets that step 5's changed arm wrote become child tasks, run as in testing decision 1 with the shipped `bc-drain-worker` or `bc-drain-planner` profile text and scratch copies of the named skills. Three runs per job per family, 12 runs. Each named always-on skill must be opened in ≥ 2 of 3 runs in every cell, and in ≥ 90% of (run, named skill) pairs overall.
   - **Claude Code.** Three parent runs with the changed `bc-durable-subagents` and `bc-subagent-driven-development` as project skills. The parent launches a general-purpose implementer on a one-line fix. Grade: the packet's first line names the skills with resolvable paths (or names, per step 2), and the child opened them in ≥ 2 of 3 runs. In every run, the parent searched the child's transcript before accepting its result (R1.7), shown in the parent's own transcript. If step 2 recorded `none` for where a parent reads a child's tool calls, this criterion is graded instead as R1.7's "says so in its report" clause: the parent's report states it could not reach the child's transcript.
   - **Codex.** The same three runs where step 3 could probe, with the same R1.7 criterion and the same `none` branch from step 3's record.

Run counts in total: 10 (Pi probe) + 16 (Claude Code: 15 arm runs + 1 path question) + up to 6 (Codex: 1 discovery + 5) + 9 (step 4: home, away, check case) + 3 + 12 + 3 + up to 3 = up to 62 short runs, plus at most one wording retry per failing cell and repeats of invalid runs.

## Out of Scope

- Descriptions that compete or are too vague to trigger (research gap 9), and the ladder's description length. These belong to separate items. Item 321 also extends the ladder's description.
- Skills reachable only by their description (gap 8), such as `bc-brainstorming`, `bc-audit-tests-and-ci` and `bc-handoff`. Which of these are real misses is a separate question.
- Naming `bc-security-audit` and `bc-performance-guardrails` in `bc-code-review` Standards (gap 7). Item 321 is rewriting that paragraph (`bc-code-review/body/SKILL.md:52`). File it after 321 lands if still wanted.
- Gemini and the other harnesses in the compatibility matrix.
- A stale-name lint check, and a usage-scan script for private logs (see Decisions 4 and 5).
- Private role settings, except as an example in the harness guide.
- Whether children *follow* a skill they opened. Each skill's own pressure tests cover that.
- Shipping Claude Code or Codex agent definition files.

## Further Notes

**For the owner, not a build step.** The 2026-12-21 log scan (`evidence/scan.py`, `evidence/an.py`, `evidence/scan2.py`) can be rerun on the owner's machine a week or two after this lands. It compares opened rates for `reviewer`, `worker` and the pipeline jobs with the 2026-12-21 tables, on both model families. The owner's private stopgaps of 2026-12-21 also affect that comparison: `defaultReads` for `worker` and `reviewer`, and corrected role skill lists.

**Measured context kept from the draft.**

- **Opened by role and family** (A, B):
  - reviewer, review skill: 42/174, 15/15;
  - re-reviewer: never ran on A, 41/41 on B;
  - worker, `bc-tdd`: 3/23, 113/210;
  - pipeline reviewer: 39/306, 70/99;
  - pipeline builder, any skill: 19/43, 377/393.
- **Children open the contract they are pointed at.** `review-contract.md` was opened in about 930 sessions and `execute-issue.md` in about 715, against about 87 for the pipeline's `SKILL.md`.
- **When a skill is opened, it is opened early.** In 58 of 60 reviewer runs the open came within the first five tool calls.
- **Cost.** The median skill entry file is about 1,700 tokens. Delivered pipeline lists cost about 7,000 to 12,000 tokens per builder launch and about 17,000 per planner launch, with `bc-draft-to-ready` at about 7,500. The owner accepted this.
- **Limits of the scan.** It covers 14 days of one owner's Pi logs, and 1,219 of 2,752 child runs have no known role. Reads by search tools are not counted, and opened does not mean followed.
