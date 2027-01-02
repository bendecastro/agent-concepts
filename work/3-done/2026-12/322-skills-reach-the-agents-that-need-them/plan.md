# Skills reach the agents that need them

Why: The skills exist, but many never reach the agent that should use them. Over 14 days of session logs, reviewers were handed the review skill in 180 runs and opened it in 60. Workers left `bc-tdd` unopened in 105 of 222 runs. Pipeline builders opened any handed skill in 49% of 436 runs. Security audit was opened in 0 of 4,101 sessions and named in 3. The owner (2026-12-21): "we create all this skills, but we need to make sure they get used", and of this finding: "i feel like this is a huge problem so make sure this gets handled carefully".
Done when:
- **Every launched child is told to read its job's core skills.** The first line of each child task sent by `bc-ready-to-done`, `bc-subagent-driven-development` and `bc-dispatching-parallel-agents` names those skills with their installed paths. Before accepting a result, the launching session checks the child's transcript for those reads and sends the child back once on a miss. The rule and the check live once, harness-neutral, in `bc-durable-subagents`.
- **The pipeline uses the owner's job lists.** These are the owner's decision of 2026-12-21. The auditor and code reviewer get none. `review-contract.md` holds every rule they need: each rule `bc-code-review` § Two-axis diff review gives a reviewer is inline, passed by the driver, added, or recorded as not needed by a drain reviewer with a reason (step 5's rule table).
- **Step 8 shows that launched children open those skills:**
  - on Pi, in both model families;
  - in Claude Code;
  - in Codex, or else `docs/guides/harnesses.md` states the Codex limit.
- **Wiring:**
  - the pipeline's install pack contains every skill it passes;
  - `scripts/public_skills.py` reports "run", "use", "follow" and "read" pointers as well as "load";
  - `docs/guides/harnesses.md` says how each harness gets skills to subagents;
  - lint reports 0 ERROR.

A rerun of the owner's private log scan is a note for the owner, not a condition (see requirements § Further Notes).
Stage: next
Blocked by: 321-proven-programming-schools-of-thought
Kind: concept
Source: owner request 2026-12-21 (blind-spot investigation), research at docs/research/2026-12-21-skill-reach-blind-spots/
Who else runs this:
- **A TypeScript web app whose owner runs `bc-subagent-driven-development` in Claude Code.** Each implementer task opens with a line naming `bc-safe-runs`, `bc-minimal-solution-ladder` and `bc-tdd` with the paths of the plugin's installed skills. If the parent cannot find a path, the line names the skills alone. Each reviewer task names `bc-code-review`. A subagent file the owner wrote with a `skills:` list gets those skills' full text preloaded. The line still names them, and the parent's transcript check counts the preload marker as a read.
- **A Go network service worked from Codex with `bc-swarm`.** Codex children inherit the parent's skill list without descriptions, so the code track's line, which names `bc-tdd` and the ladder with their `.agents/skills` locations, is what makes them read. An investigation-only track that needs no discipline gets no line.
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new. The probes use the Pi, Claude Code and Codex command-line tools already used by this repository's pressure and stranger tests, or already installed. A missing Codex tool means the step records the limit, not a new install.
Planned by: pi · anthropic/claude-opus-5-5:high
Weight: what this buys is that every child the launching skills start reads the disciplines its job needs, in three harnesses. The form chosen:
- one harness-neutral packet line in `bc-durable-subagents`;
- one list bullet each in two launchers;
- the owner's lists on the pipeline's pass line;
- one clause in the shipped worker and planner profiles;
- review-contract wording that stands on its own;
- edges, regenerated install packs and a widened lint pattern;
- one harness-guide subsection;
- probes and measurements before and after.

Considered and not built:
- **`skills:` or `defaultReads:` lists on the shipped role profiles.** Listed skills arrive as names only, and install paths differ per install.
- **Skill text embedded in role prompts.** The copies drift, and static prompts cannot express conditional lists.
- **Shipped Claude Code or Codex agent files.** The pipeline's build drain needs pi-subagents, and static lists cannot express conditional ones.
- **A stale-name lint check.** The repository text has no stale name today.
- **A copied-profile drift detector.** It already exists for checkout deploys.
- **A log-scan script.** The scan reads private logs.
- **Pasting skill text into every task.** This is kept only as the fallback a probe can trigger.

Requirements § Decisions has the evidence for each.
State model: none. The change is instruction text, relationship-graph declarations, their generated views and test results; nothing is persisted or shared at runtime. `concepts/relationships.json` and its generated views (`concepts/public-skills.json`, `docs/guides/install-packs.md`, `docs/status.md`, the `RELATIONSHIPS.md` files) have one writer, the single builder of steps 4–7. Probes write only their own new results files.
Plan review: reviewer · anthropic/claude-opus-5-5:high, changes required 2026-12-21 (round 1: two blocking findings and three notes, all applied); re-reviewer · openai-codex/gpt-6.3-astra:medium, approve with non-blocking notes 2026-12-21 (round 2; both notes applied)
Rounds: 3 blocking reviews, 0 replans
Settled:
- 2026-12-21 (owner): the goal is delivery. "i know that all we can do is make sure they read it, that's what i meant"; the token cost is accepted; plan by looking before leaping.
- 2026-12-21 13:10 and 13:13 (owner): delivery must hold in Claude Code and in Codex too.
- 2026-12-21 13:2x (owner): the pipeline's job lists (requirements § Decisions, the table under "the pipeline's job lists"). Recorded as R3. Owner decision, not agent judgment.
- 2026-12-21 (agent judgment, evidence in requirements § Decisions):
  - one read-first line for all harnesses, with pasted text as the fallback a probe can trigger;
  - lists for `bc-subagent-driven-development` and `bc-dispatching-parallel-agents`;
  - probe thresholds of 4 of 5;
  - the shipped worker and planner profiles name "the skills the first line of your task names";
  - the parent checks each child's transcript for reads of the named skills before accepting its result, and sends it back once on a miss (R1.7, in `bc-durable-subagents`);
  - a `Skills loaded:` report line is held as a step-8 fix, not required, because it is self-report and the transcript search already shows the reads;
  - no stale-name check;
  - one item with a separable cleanup step;
  - blocked by item 321.

## Steps

Steps 1–3 are probes. They write only new results files and may run in parallel, each in its own `mktemp -d` scratch folder. Steps 4–8 go to one builder in one worktree, in this order: steps 4–6 edit `concepts/relationships.json` and its generated views, so a second writer would conflict. Step 9 belongs to the integrating session.

**Definition of done for every build step (4–7):**
- Before editing:
  - recheck each cited line against the current tree, since item 321 will have landed;
  - repeat the existing-owner search (`rg` over `concepts/*/body`);
  - read the touched concepts' `RELATIONSHIPS.md`.
- Write the fixture's criteria in the concept's `tests/` before any run.
- Write a dated results file with a `Limits:` line, and search each blind or current-canon transcript for reads of the changed body before grading.
- Update each touched concept's `CONCEPT.md`:
  - a dated design-decisions entry with one line per incoming and outgoing edge (requirements § Relationship accounting);
  - provenance naming the research folder and this item;
  - status frontmatter. After that, run `python3 scripts/lint.py --write-status`.
- Where edges change, edit `concepts/relationships.json`, then regenerate one flag per lint run: `--write-relationships`, `--write-public-skills`, `--write-install-packs`, `--write-status`, then plain lint.
- Add a `CHANGELOG.md` `[Unreleased]` line per changed public skill.
- Pass the step's targeted tests and `python3 scripts/lint.py` with 0 ERROR.

- [x] **Look first on Pi: does a read-first path line make a child open its skill?** Blocked by: nothing in this item. Stories: 1, 10. Requirements: Testing Decisions 1.
  Files: new `probe-read-first-line-pi.md` in `concepts/bc-durable-subagents/tests/` (fixture, cells and grading, written before any run) and `probe-read-first-line-pi-results-<date>.md` in the same folder. The generated diff and the copied skill stay in the scratch folder.
  Done when: all 10 runs (two families, R1's line, five each; no unnamed cell, requirements § Decisions 3) are graded from transcripts, giving per cell the opened count and the tool-call index of the first read. The results file states which branch applies:
  - **(a) The path line is opened in ≥ 4 of 5 runs in both families.** Step 4 writes requirements R1 as specified.
  - **(b) Below that in either family.** Run one sharpened wording, for example "Open these files now with your read tool: …" as the task's whole first paragraph, for five runs in the failing family. If it holds, step 4 uses that wording. If it does not, step 4 writes the paste form (R1.6) for every launch.

  A model from either family that is unavailable is asked of the owner, never substituted (`AGENTS.md` § Test).
  Out of scope: real pi-subagents launches (step 8); any body edit; other skills than `bc-code-review`.
  Result (2026-12-22): branch (a). The path line was opened at tool call 1 in 5 of 5 runs for `anthropic/claude-opus-5-5` and 5 of 5 for `openai-codex/gpt-6.3-astra` (Pi 1.10.0, direct headless runs; Opus read only the first 40–200 lines). Step 4 keeps R1's line. Results: `concepts/bc-durable-subagents/tests/probe-read-first-line-pi-results-2026-12-22.md`.
  Review: covered by the combined review (last step).
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

- [x] **Look first in Claude Code: how a subagent gets a skill.** Blocked by: nothing in this item. Stories: 5, 10. Requirements: Harness facts § Claude Code, Testing Decisions 2.
  Files: new `probe-claude-code-skill-delivery.md` in `concepts/bc-durable-subagents/tests/` and `probe-claude-code-skill-delivery-results-<date>.md` in the same folder.
  Done when: arms C1–C3 have run five times each, and the path question once, with the Claude Code version recorded. The results file states each branch taken:
  - **C1, preload.** If the token appears with no read possible, preloading is confirmed, and step 7 documents `skills:` for users' own subagent files, with the skip conditions the `--debug` log shows. Otherwise step 7 says preloading was not observed on that version, which matches the one-run observation in requirements § Problem Statement, and records any debug warning.
  - **C2, path line.** If it is opened in ≥ 4 of 5 runs, the line holds in Claude Code. Otherwise step 4 gives Claude Code the paste form.
  - **Path question.** If the parent cannot find an installed path, record C3's rate. If C3 is below 4 of 5, step 4 adds one sentence telling a parent without a listed path to search its harness's skill folders for `<name>/SKILL.md` before writing the line.
  - **Where a parent reads a child's tool calls** (a path, or `none`). Found: step 7 documents the location for R1.7. None: step 8 grades R1.7's "says so in its report" clause instead of the transcript search.

  If the scratch project's agent or skill does not load under `claude -p`, record that and stop that arm. Do not reach into the user's own configuration.
  Out of scope: plugin-namespaced names in `skills:` (step 7 says to use the name `/skills` shows); agent teams; body edits.
  Result (2026-12-22): Claude Code 2.1.353, real `claude -p`. C1 preload confirmed 5 of 5 runs (debug log “Preloaded skill”, token present, no read call); C2 path line opened at call 1 in 5 of 5; C3 name only loaded via Skill at call 1 in 5 of 5; the parent found the installed path (1 of 1), so no search sentence. Child transcripts: `~/.claude/projects/<encoded-project>/<session-id>/subagents/agent-<agentId>.jsonl`. Results: `concepts/bc-durable-subagents/tests/probe-claude-code-skill-delivery-results-2026-12-22.md`.
  Review: covered by the combined review (last step).
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

- [x] **Look first in Codex: does Codex see these skills, and do its subagents read them?** Blocked by: nothing in this item. Stories: 6, 10. Requirements: Harness facts § Codex, Testing Decisions 3.
  Files: new `probe-codex-skill-delivery.md` in `concepts/bc-durable-subagents/tests/` and `probe-codex-skill-delivery-results-<date>.md` in the same folder.
  Done when: the discovery run and arm X1 (five runs) are graded, with the Codex version recorded. Skill names from the builder's home are not recorded, only counts. The results file states each branch taken:
  - **Discovery.** If it shows the repository skill, step 7 states native discovery as verified. Otherwise step 7 states it as documented but not seen.
  - **X1.** At ≥ 4 of 5 the line holds in Codex. Below that, step 4 gives Codex the paste form.
  - **Where a parent reads a child's tool calls** (a path, or `none`). Found: step 7 documents the location for R1.7. None: step 8 grades R1.7's "says so in its report" clause instead of the transcript search.
  - **Not probed.** When `codex` is missing or unauthenticated, or `exec` does not spawn a subagent, the file says `not probed: <reason>`. Step 7 then states that Codex subagent delivery is documented (inherited skills plus the line) but not measured, and step 8 skips Codex.
  Out of scope: custom Codex agent files; changing the builder's `~/.codex/config.toml`; body edits.
  Result (2026-12-22): Codex CLI 0.177.1, real `codex exec`. Discovery showed the repository skill (1 of 1): native discovery verified. X1: all 5 children ran `cat …/SKILL.md` as their first command (5 of 5); 4 of 5 parents then failed with the provider's “Invalid prompt” usage-policy flag, so relay is unmeasured. Child transcripts: `$CODEX_HOME/sessions/YYYY/MM/DD/rollout-<timestamp>-<thread_id>.jsonl`. Results: `concepts/bc-durable-subagents/tests/probe-codex-skill-delivery-results-2026-12-22.md`.
  Review: covered by the combined review (last step).
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

- [x] **Every child task opens with its core skills.** Blocked by: Look first on Pi: does a read-first path line make a child open its skill?; Look first in Claude Code: how a subagent gets a skill.; Look first in Codex: does Codex see these skills, and do its subagents read them?. Stories: 4, 5, 6, 11. Requirements: R1, R2, Testing Decisions 4.
  Files:
  - `concepts/bc-durable-subagents/body/SKILL.md`, § What every child packet adds (line 81);
  - `concepts/bc-durable-subagents/body/pi.md:42`;
  - `concepts/bc-durable-subagents/tests/pressure-task-skill-lines.md` (criteria 1–3 updated per R1.2);
  - new `tests/pressure-read-first-line.md` (away fixture) and `tests/pressure-read-first-line-results-<date>.md`;
  - `concepts/bc-subagent-driven-development/body/SKILL.md` § Implementer packet essentials (lines 52–59);
  - `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet (lines 37–46);
  - the three `CONCEPT.md` files;
  - `concepts/relationships.json` (R2 edges).

  Done when:
  - **The rule.** It stands once in `SKILL.md` § What every child packet adds, in the form steps 1–3 chose: the line, the sharpened wording, or paste, per harness where a probe split. It includes the one-sentence reason R1.2 gives.
  - **`pi.md`.** Line 42 keeps only the Pi specifics of R1.5, and names where a Pi child's transcript is for R1.7's check.
  - **Parent check.** R1.7 stands in the same section.
  - **Launcher bullets.** The two launcher bullets match R2.
  - **Paired dry run.** It is recorded: home on current canon once and changed twice, away blind once and changed twice, check case blind once and changed twice. Every changed arm meets all criteria, and the current-canon home arm omits the role default, as the old rule says. If a changed arm fails, one wording fix and a rerun of that case are allowed. A second failure stops the step with a `Replanning:` line.
  - **Edges.** The R2 edges are in `relationships.json`, and `public-skills.json` shows the R4 additions for both launchers.
  Out of scope: `bc-ready-to-done` (step 5); `bc-swarm`, council skills and the other launchers (requirements § Decisions 2); the stall paragraph item 316 plans for this skill.
  Result (2026-12-22): path branch on every harness. Rule and Pi note in `bc-durable-subagents` (SKILL.md § What every child packet adds, pi.md); launcher bullets in `bc-dispatching-parallel-agents`, `bc-subagent-driven-development` and `bc-ready-to-done` state both first-line forms. Dry runs (Terra): home current 0 of 1, changed 2 of 2; Go away blind 0 of 1, changed 2 of 2; check case changed 2 of 2 (blind 1 of 1 also passed, no lift claimed). R1.7's send-back, second-miss and no-transcript clauses and the launcher forms: reading checks. Results: `concepts/bc-durable-subagents/tests/pressure-read-first-line-results-2026-12-22.md`.
  Review: steps 4–7 Spec + Standards (bc-drain-reviewer · anthropic/claude-opus-5-5:high) changes requested 2026-12-22 (R1.7 branches untested; review contract restated bc-code-review with no edge); fixed and fix-verified (fix-verifier · anthropic/claude-sonnet-5-5:medium, approved). Combined ledger: step 9.
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low (fixes: post-review-patcher · anthropic/claude-opus-5-5, bc-drain-worker · openai-codex/gpt-6.3-astra:low)

- [x] **The pipeline hands each job the owner's skills at launch.** Blocked by: Every child task opens with its core skills. Stories: 1, 2, 3, 7. Requirements: R3, R4, R7, Testing Decisions 5.
  Files:
  - `concepts/bc-ready-to-done/body/SKILL.md:52` (§ Jobs; as item 321 leaves it);
  - `body/agents/bc-drain-planner.md:15` and its `copy-of` block at line 19;
  - `body/agents/bc-drain-worker.md:15`;
  - `body/review-contract.md:49,51` (plus any line the pointer search flags);
  - `body/roles.md:10`;
  - `tests/run-pressure.py` (the line-648 assertion as 321 leaves it, plus a planner-list assertion);
  - `tests/pressure-drain.md` scenario 24;
  - a new dry-run scenario and its results file in `tests/`;
  - new `tests/reading-check-review-contract-self-contained-<date>.md`;
  - `concepts/bc-ready-to-done/CONCEPT.md`, and the `CONCEPT.md` of each new edge target where its incoming edges are recorded;
  - `concepts/relationships.json`.

  Done when:
  - **Pass line.** Line 52 states the owner's four lists, worded as R3.1 and delivered by the step-4 rule.
  - **Worker and planner profiles.** Each tells the child to read, before anything else, the skills the first line of its task names (R3.2).
  - **Review contract.** Its pointer table shows each skill pointer driver-addressed or fully stated, with no reviewer-addressed "load". Its rule table (R3.3) marks every rule paragraph `bc-code-review` § Two-axis diff review gives a reviewer as inline, passed by the driver (line 7), added, or not needed by a drain reviewer with a one-line reason; every row marked added has its text in the contract.
  - **`roles.md`.** It carries the R7 sentence.
  - **Assertion.** `run-pressure.py`'s changed assertions pass when re-run on their own.
  - **Dry run.** Current canon once and changed twice, on a TypeScript web-app fixture (not a Markdown repository; the skill's away case). The changed arms meet every criterion of Testing Decisions 5, including that the bug-fix unit names `bc-diagnosing-bugs` and omits `bc-codebase-docs`. The same fix-once-then-replan rule as step 4 applies.
  - **Edges.** The R3.5 edges are in `relationships.json`. `public-skills.json`'s `bc-ready-to-done` list contains every skill on line 52.
  Out of scope: `execute-issue.md` wording (R3.4); the profiles' tool lists and budgets; Claude Code agent files; R5's triage of other skills.
  Result (2026-12-22): job lists, worker/planner profile line, self-contained review contract (`depends_on_contract` edge to `bc-code-review`) and roles.md note. TypeScript away dry run: current 0 of 1, changed 2 of 2. Results: `concepts/bc-ready-to-done/tests/pressure-job-skills-results-2026-12-22.md` and the reading check `reading-check-review-contract-self-contained-2026-12-22.md`.
  Review: steps 4–7 Spec + Standards (bc-drain-reviewer · anthropic/claude-opus-5-5:high) changes requested 2026-12-22 (R1.7 branches untested; review contract restated bc-code-review with no edge); fixed and fix-verified (fix-verifier · anthropic/claude-sonnet-5-5:medium, approved). Combined ledger: step 9.
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low (fixes: post-review-patcher · anthropic/claude-opus-5-5, bc-drain-worker · openai-codex/gpt-6.3-astra:low)

- [x] **Install packs and pointer lint catch up (secondary cleanup).** Blocked by: The pipeline hands each job the owner's skills at launch. Stories: 7, 8. Requirements: R5, Testing Decisions 6.
  Files:
  - `scripts/public_skills.py` lines 22–27 (comment and `_LOAD_REFERENCE`);
  - `scripts/tests/test_public_skills.py`;
  - each body line the widened pattern reports, reworded or given an edge;
  - `concepts/relationships.json`;
  - each touched concept's `CONCEPT.md`;
  - a triage table in a new `concepts/bc-ready-to-done/tests/reading-check-pointer-triage-<date>.md`, or the step's results file.

  Done when:
  - **Pattern.** The widened pattern matches the verbs in R5.
  - **Unit tests.** Each new verb and the "load and follow the repo-available" form have a case in `test_public_skills.py`. The negation, self and listed cases still pass, run on their own (`python3 -m pytest scripts/tests/test_public_skills.py`).
  - **Triage.** Every hit is triaged in the table, as a `loads` edge or a rewording.
  - **Lint.** It reports no unlisted-load ERROR, and `concepts/public-skills.json` and `docs/guides/install-packs.md` are regenerated. `bc-to-tickets` lists `bc-plan-slicing`, unless the triage records why the pointer is not a load.
  Out of scope: description fixes; stale-name checks; skills reachable only by description.
  Result (2026-12-22): load-reference pattern widened (`scripts/public_skills.py`, `test_directives_require_install_edges`); pointer triage across 15 bodies with new loads/hands_off edges (`reading-check-pointer-triage-2026-12-22.md`); install packs and public-skills regenerated.
  Review: steps 4–7 Spec + Standards (bc-drain-reviewer · anthropic/claude-opus-5-5:high) changes requested 2026-12-22 (R1.7 branches untested; review contract restated bc-code-review with no edge); fixed and fix-verified (fix-verifier · anthropic/claude-sonnet-5-5:medium, approved). Combined ledger: step 9.
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low (fixes: post-review-patcher · anthropic/claude-opus-5-5, bc-drain-worker · openai-codex/gpt-6.3-astra:low)

- [x] **Harness guide: how each harness gets skills to subagents.** Blocked by: Look first in Claude Code: how a subagent gets a skill.; Look first in Codex: does Codex see these skills, and do its subagents read them?; Install packs and pointer lint catch up (secondary cleanup). Stories: 5, 6. Requirements: R6.
  Files: `docs/guides/harnesses.md` (new subsection after § Compatibility matrix; the Codex row at line 54; § Unknowns to resolve at line 122 if a probe left something open); `docs/guides/bootstrap.md:32`; `index.md` and `.bc-agent/log.md` if the deploy or portability text changes.
  Done when:
  - **Subsection.** It states, per harness, how a skill reaches a subagent and the line the launching skills write, each fact cited to the docs or a step 1–3 results file.
  - **Codex text.** The Codex row and the bootstrap paragraph no longer say Codex needs `AGENTS.md` references for skills.
  - **Codex limit.** Any Codex limit from step 3 is stated.
  - **R1.7 per harness.** For Claude Code and Codex: where a parent reads a child's tool calls (steps 2 and 3), or that it cannot and says so in its report; and whether "send back" is a follow-up to the same child or a relaunch with the same packet.
  - **Private settings.** Owner-private settings appear only as an example.
  - **Accuracy check.** It is recorded in the step's commit message or a short note in the Claude Code results file.
  - **Lint.** It passes (links and host paths).
  Out of scope: Gemini and the other harness rows; kernel delivery text.
  Result (2026-12-22): `docs/guides/harnesses.md` § skills in subagents, Codex row and the bootstrap Codex paragraph; accuracy check in the Claude Code probe results; stale Codex claims in `AGENTS.md` and the guide corrected after review.
  Review: steps 4–7 Spec + Standards (bc-drain-reviewer · anthropic/claude-opus-5-5:high) changes requested 2026-12-22 (R1.7 branches untested; review contract restated bc-code-review with no edge); fixed and fix-verified (fix-verifier · anthropic/claude-sonnet-5-5:medium, approved). Combined ledger: step 9.
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low (fixes: post-review-patcher · anthropic/claude-opus-5-5, bc-drain-worker · openai-codex/gpt-6.3-astra:low)

- [x] **Measure: launched children open their skills.** Blocked by: The pipeline hands each job the owner's skills at launch.; Harness guide: how each harness gets skills to subagents. Stories: 1, 2, 5, 6, 10. Requirements: Testing Decisions 8.
  Files: new `concepts/bc-ready-to-done/tests/measure-skill-delivery-results-<date>.md` (Pi pipeline jobs) and an added section in `concepts/bc-durable-subagents/tests/probe-claude-code-skill-delivery-results-<date>.md` and the Codex results file.
  Done when:
  - **Pi.** In 12 runs, every named always-on skill is opened in ≥ 2 of 3 runs per job and family, and ≥ 90% of (run, named skill) pairs overall.
  - **Claude Code.** In 3 runs, the parent's packet carries the line (or the paste), the child opened the skills in ≥ 2 of 3, and the parent ran R1.7's transcript check in every run before accepting the result. If step 2 recorded `none` for where a parent reads a child's tool calls, the last criterion is instead that the parent's report says it could not reach the transcript.
  - **Codex.** The same, where step 3 could probe, with step 3's record deciding the last criterion.

  A cell below its bar gets one rerun after one named fix, with its fixtures rerun. The fix is one of:
  - step 1's sharpened wording;
  - a required `Skills loaded: <names>` first line in the child's report, which the parent checks against the child's tool calls where the harness shows them, not only against the line;
  - the paste form.

  The results file records which fix and why. A second miss stops the item with a `Replanning:` line naming the cell.
  Out of scope: the owner's long-run log rescan (requirements § Further Notes); whether children follow the skills.
  Result (2026-12-22): Pi first round 41 of 54 required pairs (Astra 3 of 3 everywhere, Opus missed); named fix: step 1's sharpened wording on Pi; rerun 54 of 54. Claude Code: children opened ≥ 2 of 3; parent check first 2 of 3 (C2b counted path strings the task already contains) → driver-named fix, one R1.7 clause (look for the read call), rerun parents 3 of 3. Codex: reads 3 of 3, parent checks 3 of 3 (already inspected calls); first-line criterion unobservable (spawn payload encrypted). Results: `concepts/bc-ready-to-done/tests/measure-skill-delivery-results-2026-12-22.md` and the probe results files.
  Review: step 8 re-review (re-reviewer · openai-codex/gpt-6.3-astra:medium) changes requested 2026-12-22 (launcher forms, Claude Code parent check); fixed and fix-verified (fix-verifier · anthropic/claude-sonnet-5-5:medium, approved).
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

- [ ] **Combined review and full gate on the integrated change.** Blocked by: Measure: launched children open their skills. Done by the integrating session.
  Done when:
  - One independent review of the combined diff lists each new or changed rule branch with its test:
    - step 4's rule and launcher bullets;
    - step 5's lists, planner profile and review contract;
    - step 6's pattern.
  - The full gate passes once on the integrated tree.
  - `concepts/public-skills.json` still lists every skill on `bc-ready-to-done/body/SKILL.md:52` for `bc-ready-to-done`.
  Out of scope: release.
  Review (2026-12-22): the combined diff was reviewed in two passes (steps 4–7, then step 8 with the merged fixes), both fixed and fix-verified; after two blocking reviews in a row no third whole review ran (`bc-code-review` review loops). Branch ledger: run folder `reviews/322-combined-ledger.md`. `public-skills.json` lists every non-role skill on `bc-ready-to-done/body/SKILL.md:52` (driver check, none missing). Gate: pending, batch gate.

  Gate: pass scripts/gate at 272cfae0 2026-12-22
## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs in 0.14.0; live child and probe runs unknown) | Probes: 10 Pi + 16 Claude Code + up to 6 Codex ≈ 32 (no no-name arms; the logs give that baseline). Dry runs: 9 (step 4: home, away, check case) + 3 (step 5) = 12. Measurement: 12 Pi + 3 Claude Code + up to 3 Codex ≈ 18. At most one sharpened rerun per failing cell, plus repeats of invalid runs. Up to 62 before retries and invalid-run repeats. | five per probe cell, so a 4-of-5 bar can be told apart from the logged 14 of 18; dry runs follow the pair rule (one comparator, two changed); three per measurement cell, because the probes already settled the mechanism | steps 1–3 together, each harness in its own scratch folder; each step's cases in one batch from a frozen copy of the bodies | the builder drafts step 4's text for each possible probe outcome |
| Worker build with pressure tests (6–19 min each in the 0.15.0 batch) | 1 builder for steps 1–8 | steps 4–6 share `relationships.json` and its generated views | one worktree, steps in order after the parallel probes | write the next step's fixture and criteria |
| Review round (1–3 min each) | the plan review, then one combined build review (step 9) | batch rule: one independent review of the combined diff | the build review gets every results file and the regenerated views | gather exact-tree validation evidence |
| Local full gate (about 7 min) | 1 on the integrated tree | lint, generated views and install packs change | after review fixes, on the final tree | draft the CHANGELOG and log lines |

## Notes

- **Owner suggestion for the Claude Code and Codex steps (2026-12-21, during the drain, quoted in the run manifest `~/.local/state/bc-swarm/2026-12-21-drain-pipeline/manifest.md` § Owner instructions):** "launch some codex and claude instances if needed to check that things actually work in those harnesses. you can even coordinate with the agents in those harnesses after you spawn them if needed." The driver took it up: the look-first steps for Claude Code and Codex and the measuring step use real `claude` and `codex` instances started by the driver or builder, and the driver may talk to those instances to check what a child received and read. This changes how the steps are evidenced, not their acceptance.

- **Later count from one Claude Code run (2026-12-21, after planning; reported by the session that ran it, not re-graded here).** In nine child transcripts, skills listed in the role file were in context in 9 of 9 with no load call. Skills the role file did not list were loaded by 3 of 3 children whose task told them to load them and by 0 of 6 not told. A companion file named only by its path was skipped by at least two reviewers. Step 2's path-line arm is the check of that last point; its paste fallback applies if the arm fails.
- **Overlap with item 321 (active, not built), which sets the `Blocked by:` line.** Item 321's first build step does the following:
  - rewrites `concepts/bc-ready-to-done/body/SKILL.md:52` (the builder pass list, R11);
  - changes `tests/run-pressure.py:648`, `tests/pressure-drain.md:40` and `tests/scenario-work-items.md:58–59`;
  - adds `bc-ready-to-done → bc-codebase-design loads`.

  Its later steps edit `concepts/relationships.json` and regenerate `concepts/public-skills.json`, `docs/guides/install-packs.md` and `docs/status.md`. Steps 4–6 here edit the same line and files, so they must start from 321's landed text.

  Steps 1–3 touch none of these files. If the parent wants the probes run before 321 lands, it can run them as a separate run, because they write only new results files in `concepts/bc-durable-subagents/tests/`.
- **Overlap with item 316 (draft).** It adds a paragraph after **Worker deadlines and checkpoints** in `concepts/bc-durable-subagents/body/SKILL.md` (around line 65) and edits `body/pi.md` § Failure modes. This item edits § What every child packet adds (line 81 onward) and `pi.md:42`, which are different lines. Both change that concept's `CONCEPT.md` status frontmatter. Whichever lands second merges the `test_status` line, so the order does not matter.
- **Overlap with item 319 (ready).** It edits `docs/guides/harnesses.md` lines 51, 55, 80 and 82. This item edits line 54 and adds a subsection, which are different lines, so the order does not matter. Item 318 touches none of these files (`rg` over its file for the paths above found none).
- **Split option.** Step 6 (pointer lint and install-pack triage) is independent cleanup and could be its own item, blocked by this one's step 5. It is kept here because it shares `relationships.json` with steps 4–5.
- **Stale claims in the research, rechecked during planning:**
  - Gap 11 says nothing detects copied role drift. In fact `scripts/deploy-local-skills.py:233` warns for checkout deploys; only package users lack a warning (R7).
  - Gap 12 calls it unverified whether Codex reads `~/.agents/skills`. The Codex docs say it does, so `docs/guides/harnesses.md:54` and `docs/guides/bootstrap.md:32` are stale.
  - Gap 10 says unresolved skill names are disputed. pi-subagents 0.90.0 returns `Skills not found: <names>` for an unknown name (`src/runs/foreground/execution.js:1924`), but an alias still resolves silently.
  - Gap 12 calls Claude Code's `skills:` field unverified. Its docs confirm the field preloads full text.
- **Outside evidence, uncounted.** A Claude Code session draining another project reported on 2026-12-21 that:
  - role files' `skills:` lists did not make children load the skills;
  - a reviewer skipped a read-first path when its task carried a detailed question list.

  It proposed three candidates:
  - a first-line instruction in role bodies. Adopted for the shipped worker and planner profiles, measured in step 8.
  - a checked `Skills loaded:` report line. Held as a step-8 fix.
  - settling whether `skills:` preloads. Step 2's C1 arm.

  The question-list condition is built into the step 1 and step 2 fixtures.

  A second Claude Code session (13:33 GMT) checked five subagent transcripts. It found that role-listed `skills:` were preloaded every time, which matches the docs and outweighs the first report. Skills beyond the role list loaded only when the task named them. Step 2 still confirms this.

  Its question was whether a packet bullet plus a parent check belongs in `bc-durable-subagents` § What every child packet adds. The answer, as agent judgment: the parent check yes (R1.7, step 4); a required report line no, because with the transcript search in place it adds nothing.

  Details are in requirements § Problem Statement and § Decisions 7–8.
- **Requirements home.** The requirements stay in this item. `.bc-agent/AGENTS.md:23` keeps a feature's requirements in its work item; `docs/PRD.md` is product-level.
- **Left out, one line each:** competing or vague descriptions (gap 9); description-only skills (gap 8); `bc-security-audit` and `bc-performance-guardrails` in `bc-code-review` Standards (gap 7, which waits on 321's rewrite of that paragraph); Gemini; a usage-scan script.
- **Owner's own follow-up.** A week or two after this lands, rerun the 2026-12-21 scan on his logs, on both model families.

## Outcome

Every launched child now opens its core skills. `bc-durable-subagents` requires a first task line naming each core skill with its installed path (Pi: "Open every one of these files now with your read tool, before anything else, and follow them: …"; elsewhere "Before anything else, read and follow these skills: …"), and the parent checks the child's transcript for the read call before accepting. The three launchers (`bc-dispatching-parallel-agents`, `bc-subagent-driven-development`, `bc-ready-to-done`) state both forms; `bc-ready-to-done` gives each job its skill list, a self-contained review contract and worker/planner profiles that read first-line skills first; the load-reference lint is wider and fifteen bodies' pointers were triaged; the harness guide documents skill delivery per harness. Probes (dde084fc) and steps 4–8 (c7146905). Measured: Pi 54 of 54 required pairs after one named fix, Claude Code and Codex children read their skills and parents checked 3 of 3 (Claude Code after one named fix); Codex's first-line criterion is unobservable (encrypted spawn payload).

Spent: 3h 34m active, 46.8M tokens, $28.96 (estimated; pi 21 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
