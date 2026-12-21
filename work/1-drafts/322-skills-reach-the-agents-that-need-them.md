# Skills reach the agents that need them

Why: The skills exist, but many never reach the agent that should use them. Over 14 days of session logs, reviewers were handed the review skill in 180 runs and opened it in 60; workers left `bc-tdd` unopened in 105 of 222 runs; pipeline builders opened any handed skill in 49% of 436 runs. Security audit was opened in 0 of 4,101 sessions, naming in 3. The owner (2026-12-21): "we create all this skills, but we need to make sure they get used", and of this finding: "i feel like this is a huge problem so make sure this gets handled carefully".
Done when: every role's core skills are in the child's context at launch, for the pipeline's four jobs and for the other skills that launch children, without relying on the child choosing to open a file; a repeat of the 2026-12-21 log scan shows it, on the model family that opened least as well as the one that opened most. The wiring gaps below (install packs, pointer wording, stale names, lint) are secondary cleanup in the same item.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner request 2026-12-21 (blind-spot investigation), research at docs/research/2026-12-21-skill-reach-blind-spots/

## Steps

- [ ] Plan this item.

## Evidence for planning (2026-12-21)

**The goal, set by the owner (2026-12-21):** "i just need to make sure subagents apply the freaking skills", and "all we can do is make sure they read it, that's what i meant". The item guarantees delivery: the skill text reaches the agent. Whether the agent then follows it is what each skill's own pressure tests cover. He chose this goal over leaving it to planning, and accepts the token cost.

**First thing to look up:** pi-subagents 0.90.0 documents no setting that puts a skill's text into a child's prompt. Its skills section says "the agent reads the full skill file only when the task matches", and the child prompt carries name, description and location only. The mechanisms it does have: a role's `defaultReads` or a launch's `reads` (prefixes the task with a `[Read from: …]` line, an instruction the child may still skip), the role's `systemPrompt`, and the task text itself. This is from one reading of its `docs/agents.md`; check the current version and its source before choosing. The owner's rule for Pi feature gaps is to search existing packages first. For strangers the lever has to be text this repository ships: the packets that skills write and the pipeline's role profiles.

Full reports: [docs/research/2026-12-21-skill-reach-blind-spots/](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md). Line numbers below were read on 2026-12-21 and will move; recheck each before relying on it.

**How the owner wants it planned:** "when we plan it, it will have to be done smartly, by looking before leaping as we go". Read this as: one gap at a time, each with a measurement before and after, and no broad change (such as loading every skill into every child) made on the strength of the counts alone.

### How a skill reaches an agent today

- **Parent sessions** see every deployed skill's name and description, and open the file when the description matches.
- **Child agents under pi-subagents** start clean. A role's listed skills arrive as name, description and file location only: "The prompt includes skill metadata and the file location; the agent reads the full skill file only when the task matches" (pi-subagents `docs/agents.md`, near line 630). The child decides whether to open the file.
- **A skill named in another skill's text** ("load `bc-x`") reaches a child only if that skill is also in the child's list or the text gives a path. This is inferred from the pi-subagents docs; no launch was run to prove it.
- **The pipeline's four shipped roles** (`concepts/bc-ready-to-done/body/agents/bc-drain-*.md`) set `inheritSkills: false` and have no `skills:` line. Everything they get comes from the driver's packet text.
- **A stranger's install** contains what `concepts/public-skills.json` lists as a skill's needs, which is built from `loads` edges in `concepts/relationships.json`.

A skill therefore fails to reach an agent in one of three ways: the file is not there (install pack, missing skill, stale name), nothing makes the agent open it (listed but not read, or named with no path), or the agent opens a companion file that does not hold the rule.

### Measured: listed is not opened

| Role | Runs with the skill listed | Result |
| --- | --- | --- |
| reviewer | 180 | review skill opened in 60, not opened in 120 |
| worker | 222 | `bc-tdd` not opened in 105; `bc-minimal-solution-ladder` not opened in 122 |
| pipeline builder | 436 runs; only 59 carried a skill list, the rest got skills as task text | 49% opened any handed skill |
| re-reviewer | 41 | 41 opened a handed skill |
| planner | 2 | both predate its default skills; nothing to conclude |

Skills opened most (sessions, parent/child): `bc-tdd` 210/578, `bc-safe-runs` 203/531, `bc-minimal-solution-ladder` 171/429, `bc-code-review` 189/384, `bc-codebase-docs` 79/220, `bc-diagnosing-bugs` 46/82. Skills that should apply often and are almost never opened: `bc-security-audit` 0, `bc-unslop` 1, `bc-find-bugs` 1, `bc-naming-things` 3, `bc-plain-language` 10, `bc-performance-guardrails` 23, `bc-codebase-design` 27.

Companion files are opened far more than the entry file in the pipeline skill: `review-contract.md` about 930 sessions and `execute-issue.md` about 715, against about 87 for `SKILL.md`. Children go straight to the contract they are pointed at.

Limits: 14 days of one owner's Pi logs; 1,219 of 2,752 child runs have no known role, and pressure-test sandboxes among them inflate counts; reads through search tools are not counted; opened does not mean followed; the scan scripts (`evidence/scan.py`, `evidence/an.py`) were not re-run by a second agent.

### Measured: model and wording (follow-up scan, same day)

Report: `evidence/wording-and-model.md` in the research folder. The owner's reading before the scan: the reviewer did not open the skill because it runs on a different provider's model than the re-reviewer. The scan supports that and adds that wording matters for the model that opens least.

Opened rate by role and model family (model names are in the report; A is the family the owner's `reviewer` ran on, B the family his `re-reviewer` ran on):

| Role, skill | Family A | Family B |
| --- | --- | --- |
| reviewer, review skill | 42 of 174 | 15 of 15 |
| re-reviewer, review skill | never ran | 41 of 41 |
| worker, `bc-tdd` | 3 of 23 | 113 of 210 |
| pipeline reviewer, review skill | 39 of 306 | 70 of 99, and 0 of 20 on one older model on one day |
| pipeline builder, any skill file | 19 of 43 | 377 of 393 |

- **The role prompt is not the cause.** Reviewer and re-reviewer receive the same pi-subagents skills block ("Use the read tool to load a skill's file when the task matches its description") and neither role's own text mentions skills.
- **Wording matters for family A.** Among its reviewer runs: the task named the review skill, opened in 38 of 70; did not name it, 4 of 104; gave the `SKILL.md` path, 14 of 18; named it with a verb but no path, 20 of 40; named it only as a label, such as "(bc-code-review: Spec fidelity and Standards)", 4 of 12. Family B opened it whether or not the task named it.
- **Wording that went with opening:** an instruction with the path ("Read first: `<path>/SKILL.md`"), or a plain instruction ("Read bc-code-review.", "Load the `bc-code-review` skill."). **Wording that did not:** the name in parentheses or as "per bc-code-review".
- **Task fit explains little.** Of 26 sampled unopened reviewer runs, about 19 were plain diff or plan reviews.
- **Pipeline packets steer away from the skill.** Unopened runs lean toward packets that point at `review-contract.md` or at a task file; those children read the contract and stop there. So a rule that lives only in the review skill's entry file does not reach a pipeline reviewer on family A.
- **When a skill is opened it is opened early** (within the first five tool calls in 58 of 60 reviewer runs). A child that has not opened it by then will not.
- **Not separated:** model and workflow are confounded (the re-reviewer ran on family B only; family B reviewer runs cluster on three days); 32 of 192 reviewer tasks point to a task file whose wording was not read; the scan undercounts reads by relative path or search (up to 13 more of the 174). Worker task wording was not analysed.
- **Cheapest experiment to separate them:** one fixed small diff, the `reviewer` role in every cell, two models by two packets (skill unnamed, against the same packet opening with "Read `<path>/bc-code-review/SKILL.md` first."), about five runs per cell, counting reads of the entry file.

What this means for the fixes below: skill text and packets cannot assume the reader opens a listed skill, so the public lever is packet wording, an instruction with a resolved path as the packet's first lines; and rules a pipeline child must follow belong in the contract file it is pointed at.

### Gaps in this repository, worst first

1. **The pipeline builder is told to use skills it is never handed.** `concepts/bc-ready-to-done/body/execute-issue.md:19` "use `bc-codebase-design` vocabulary", `:23` "load `bc-performance-guardrails`", `:29` "follow the repo-available `bc-codebase-docs`", `:21` `bc-diagnosing-bugs`, `:27` `bc-optimize-code`. The pass list at `body/SKILL.md:52` hands the builder the ladder and safe-runs always, and `bc-tdd`, `bc-diagnosing-bugs`, `bc-optimize-code` where applicable. Item 321 (requirement R11, owner decision) adds `bc-codebase-design` to every implementation packet. `bc-codebase-docs` and `bc-performance-guardrails` stay unpassed.
2. **The pipeline's install pack omits skills the driver is told to pass.** `public-skills.json` needs for `bc-ready-to-done`: `bc-code-review`, `bc-codebase-docs`, `bc-durable-subagents`, `bc-performance-guardrails`, `bc-safe-runs`, `bc-tdd`. Missing: `bc-minimal-solution-ladder` (edge is `depends_on_contract`, not `loads`), `bc-diagnosing-bugs` and `bc-optimize-code` (no edge), `bc-draft-to-ready` (passed to the planner), and `bc-codebase-design` until item 321 lands. A stranger who installs the pipeline alone cannot pass what the text tells them to pass.
3. **The shipped pipeline roles carry no default skills.** `grep '^skills:' concepts/bc-ready-to-done/body/agents/*.md` returns nothing. Every skill depends on driver prose surviving into each packet.
4. **Other ways of executing a plan hand builders almost no coding discipline.** Every `bc-*` name in `bc-executing-plans`: `bc-finishing-development-branch`, `bc-safe-runs`. In `bc-subagent-driven-development`: `bc-code-review`, `bc-dispatching-parallel-agents`, `bc-durable-subagents`, `bc-minimal-solution-ladder` (one line), `bc-safe-runs`. In `bc-writing-plans`: `bc-naming-things`, `bc-safe-runs`. None names `bc-tdd`, `bc-codebase-design` or `bc-diagnosing-bugs`. `bc-tdd`'s only `loads` callers are the kernel (optional for strangers), `bc-ready-to-done`, `bc-swarm` and `bc-code-review`.
5. **Lint's load check misses most real wordings.** `scripts/public_skills.py:26` matches only "load" or "invoke" directly before the name. Pointers with no edge that it does not report: `bc-to-tickets/body/SKILL.md:15` "Run `/bc-plan-slicing`" (that skill's install pack is empty, so a stranger's copy cannot slice); `bc-to-spec:21` "Run `/bc-to-tickets`"; `bc-improve-codebase-architecture:63` "run `bc-grilling`"; `bc-setup-project:163` "use `/bc-prototype`"; `bc-subagent-driven-development:50` "use `bc-dispatching-parallel-agents`"; `bc-swarm:48` "use `bc-subagent-driven-development`"; the pipeline's `execute-issue.md:19,21,27`, `review-contract.md:49`, `architecture-observation.md:3`; and "load and follow the repo-available `x`", where words sit between "load" and the name. Eight "follow `bc-domain-modeling`" pointers have only non-`loads` edges. Item 321 adds the edges into `bc-codebase-design` and `bc-to-spec → bc-prd-drafting`; the rest stay.
6. **Skill names with no path in text a child reads.** `bc-durable-subagents/body/pi.md:42` already requires "`Read and follow <resolved installed SKILL.md path(s)>`", but `execute-issue.md` and `review-contract.md` name skills bare, and `bc-swarm`, `bc-subagent-driven-development`, `bc-dispatching-parallel-agents` and `bc-executing-plans` give no skill-path guidance at all.
7. **Rules that apply at another skill's moment, where that skill never names them.** `bc-code-review` lists "security" under Standards but never names `bc-security-audit` (whose only `loads` caller is `bc-council-audit-security`); it does not name `bc-performance-guardrails` either. `bc-diagnosing-bugs` has no `loads` caller. `bc-codebase-docs` is not named by `bc-executing-plans`, `bc-subagent-driven-development` or `bc-finishing-development-branch`. Lint already warns that `bc-file-findings:14,18` and `bc-find-bugs:85` name a planning moment with no edge from `bc-draft-to-ready`.
8. **Skills reachable only by their description.** No incoming edge and no mention in any body: `bc-audit-tests-and-ci`, `bc-brainstorming`, `bc-handoff`, `bc-usability-testing`, `bc-design-powerful-simplicity`, `bc-seo`, the JSON Canvas and Obsidian skills, `bc-self-improve` and the council audit chains. Some are user-invoked by design. The likely real misses: an undesigned idea goes to coding without `bc-brainstorming`; a slow gate never triggers `bc-audit-tests-and-ci`; a filling context never triggers `bc-handoff`.
9. **Descriptions that compete or are too vague to trigger.** `bc-to-tickets` and `bc-plan-slicing` open with nearly the same sentence; `bc-to-spec` and `bc-prd-drafting` both say synthesize without interviewing; `bc-executing-plans` and `bc-subagent-driven-development` both say they execute a written plan in the current session. `bc-security-audit`'s description names no code moment (auth, input parsing, secrets, permissions). `bc-codebase-design` triggers on "designing a module's interface", which an agent adding a field does not think it is doing. The ladder's description is 1,017 characters against the Agent Skills cap of 1,024, and item 321 extends it.
10. **Renamed skills leave stale names behind.** The deploy keeps an alias folder for each old name, so a stale name still resolves and nothing warns. 54 alias names exist (for example `bc-ui-design` for `bc-design`, `bc-plan-to-pipeline` and `bc-pipeline-to-done` for the planning and pipeline skills, and every unprefixed name). Found stale on the owner's machine on 2026-12-21 and fixed there by hand: a role's default skill list, a role prompt, a copied pipeline role profile, three role descriptions and a routing skill. A skill that was removed outright (`bc-qmd`) stayed as a role's only default and in a routing table with nothing reporting it. Whether pi-subagents warns on an unresolved skill name is disputed between its docs ("The result summary shows a warning") and the owner's routing notes ("dropped without a warning"); unverified.
11. **Copied role profiles drift.** The owner's copies of the four pipeline role profiles all differ from `concepts/bc-ready-to-done/body/agents/`; the oldest copy dates from 2026-11-25 against a repository version of 2026-12-18. `body/roles.md` tells users they may copy a profile to pin a model; nothing tells them the copy then stops updating, and nothing detects it.
12. **Other harnesses.** Codex's own skills folder holds seven unrelated skills and Gemini's none; `docs/guides/harnesses.md` says both get skills through AGENTS.md or a bootstrap prompt. Whether Codex now reads the shared skills folder natively is unverified. Claude Code's subagent files carry `skills:` lists generated from the Pi role settings; whether Claude Code puts a listed skill's text in front of its subagent, or only the name as Pi does, is unverified.

### What item 321 already covers

`loads` edges into `bc-codebase-design` from `bc-code-review`, `bc-tdd`, `bc-prd-drafting` and the pipeline; `bc-to-spec → bc-prd-drafting`; `bc-codebase-design` on every pipeline implementation packet (R11). Its check for R11 reads the instruction line; it does not measure whether builders open the skill. Plan this item so it does not edit the same lines of `bc-ready-to-done/body/SKILL.md` while 321 is being built.

### Changed on the owner's machine on 2026-12-21 (private configuration, not this repository)

These are the owner's stopgaps and a first experiment; a stranger gets none of them.
- `worker` and `reviewer` now get a "read these files first" line at the top of every task for their core skills (pi-subagents' `defaultReads` role setting, which prefixes the task with `[Read from: …]`). A launch that passes its own reads replaces the list.
- `bc-safe-runs` added to the default skills of the three implementation roles.
- The missing `bc-qmd` skill removed from the `locator` role and the routing table; renamed skill names corrected in role settings, two role prompts and the routing skill.
- `planner` got four default skills earlier the same day.

This gives planning a ready before-and-after: the same log scan, run after a week or two, shows whether a read line at the top of the task changes the opened rate for `worker` and `reviewer`, against roles left unchanged.

### Possible fixes, cheapest first (not decided)

- Edges and regenerated install packs for gaps 2, 5 and 7 (mechanical once each pointer is triaged as a real load or a mere mention).
- Widen `_LOAD_REFERENCE` in `scripts/public_skills.py` to "run", "use", "follow" and "load and follow the repo-available", then triage each hit: add a `loads` edge or reword to "see".
- `skills:` frontmatter on the shipped pipeline roles, so packets add to a base list.
- A read-first line with a resolved path in the packets the pipeline, `bc-subagent-driven-development` and `bc-swarm` write, as `bc-durable-subagents` already requires.
- One sentence each in `bc-code-review` Standards naming `bc-security-audit` and `bc-performance-guardrails` at their moments.
- A lint check that a name in a role's skill list, a routing line or a body is a current concept name and not an alias or a removed skill; and a way to see that a copied role profile has fallen behind.
- A repeatable usage measurement (the scan script generalised), so "is this skill used" has an answer on any machine.
- Description fixes for gap 9; a lint warning near the description size cap.

### Open points for planning

- **What should a child be made to open, and what should stay optional?** Forcing every listed skill open on every launch costs tokens on tasks the skill does not fit (a worker editing configuration reads `bc-tdd`). The owner rejected inheriting all skills for the same reason (about 13,000 tokens of descriptions per launch). The measurement does not show how many of the unopened cases were tasks where the skill did not apply.
- **Opened is not followed.** A higher opened rate is the nearest measurable thing, not the goal. Pressure tests already grade behaviour with a skill loaded; nothing grades behaviour when the skill is merely listed.
- **One mechanism or several?** Role defaults, packet lines, read-first lines, paths in bodies and edges each fix a different failure. Planning should say which failure each fix addresses and measure that one.
- **What a stranger can use.** Role settings are private to each user. The public levers are packet text in skills that launch children, the shipped pipeline role profiles, install packs, lint and the harness guides.
- **Which of the never-opened skills are a problem.** `bc-security-audit` at 0 is a gap if reviews of trust-boundary changes should use it; `bc-seo` at 2 is not. Decide per skill.
- **Test shape.** Most fixes here are wiring, where a reading check or a lint test fits; a change to what children are told to open is a behaviour claim and needs the paired runs the test rule asks for, graded on what the child opened and did.
- **Order.** Run the two-by-two experiment above first; it is cheap and says whether a path instruction alone closes the gap on the model that opens least.
- **Forcing is affordable.** The median skill entry file is about 1,700 tokens (estimated at four characters per token); a role's own three or four skills come to roughly 5,600 to 10,000 tokens per launch. The owner (2026-12-21): "i am pretty sure it's fine to pay the cost". Companion files and the few very large entry files (the pipeline skill at about 15,000) should stay read-on-demand.

**Rough cost:** large if taken whole; it splits naturally into (a) wiring and lint, (b) what children are told to open, (c) descriptions, (d) other harnesses. Planning may turn it into a map of decision steps.

**Overlaps:** 321-proven-programming-schools-of-thought (edges into `bc-codebase-design`, the pipeline packet line, ladder and design descriptions).
