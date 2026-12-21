# Skill usage measured from Pi session logs (read-only)

## Window and method
- **Window:** session files with mtime in the last 14 days (to 2026-12-21). **4,101 `.jsonl` files scanned: 1,349 parent sessions, 2,752 child runs** (paths containing `/run-N/` or `/async-…/`).
- **Script:** `/tmp/su/scan.py` (streams each file; scans only tool-call lines) + `/tmp/su/an.py`. Results are in `/tmp/su/scan.json`. A "read" is a `toolCall` named `read` whose `path`, or a `bash` call using `cat|sed|head|tail|less|bat`, matches `(/skills/|/concepts/)<name>/(body/)?<file>.md`. Sessions are counted per distinct file. The system-prompt skill list does not count as a read.
- **Aliases collapsed:** 133 folders under `~/.pi/agent/skills` resolve to **79 concepts** (realpath of the symlink). Unprefixed names such as `tdd`, `code-review` and `brainstorming` are aliases. Their zero counts are expected and are not blind spots.
- **Role attribution:** from `<active_agent name="…">` in the child's system message, or from the parent's `Async: <agent> [<runId>]` text, or from `runs/async-subagent-runs/*/status.json` steps. **1,219 of 2,752 children have an unknown role.** Most of those are older or synchronous runs and pressure-test sandboxes.
- **"Handed" skill:** a skill that appears in the child's `<available_skills>` block (system or first user message), or whose name appears in the task text.
- **Delivery check:** `pi-subagents/docs/agents.md:630` says: "The prompt includes skill metadata and the file location; the agent reads the full skill file only when the task matches." Lines 656-664 show `<available_skills>` with name, description and location only. So a child's default skills are **not injected as text**, and a file read is the right signal for children. **Parents are different.** A slash-invoked skill (`/skill:x`) is injected as `<skill name="x">` text without a read. I found 51 of 1,349 parent files containing such blocks: bc-self-improve 36, bc-plan-to-pipeline 18, bc-code-review 12, bc-ui-design 11, bc-pipeline-to-done 8, bc-ready-to-done 6, bc-subagent-driven-development 3. These are occurrence counts, not session counts. Parent counts below therefore undercount slash-invoked skills.

## Measured: most opened (SKILL.md, sessions; parent / child)
bc-tdd 210/578 · bc-owner-notes 96/648 · bc-safe-runs 203/531 · bc-minimal-solution-ladder 171/429 · bc-code-review 189/384 · bc-codebase-docs 79/220 · bc-diagnosing-bugs 46/82 · bc-design 28/55 · bc-durable-subagents 47/14 · pi-subagent-routing 48/11 · bc-design-powerful-simplicity 28/25 · bc-codebase-design 13/14 · bc-performance-guardrails 4/19 · bc-optimize-code 1/15 · bc-plain-language 2/8.

## Measured: never or almost never opened (concept-level, ≤3 sessions)
- **0:** bc-security-audit, bc-brainstorming, bc-finishing-development-branch, bc-subagent-driven-development (3 slash injections), bc-to-spec, bc-to-tickets, bc-wiki-maintain, bc-obsidian-*, bc-json-canvas, omarchy-make-*, typesafe-ai, third-party, tuios, crypto-address-picker, find-skills.
- **1–3:** bc-unslop 1, bc-find-bugs 1, bc-executing-plans 1, bc-usability-testing 1, council-* 1–3 each, bc-writing-plans 2, bc-teach 2, bc-seo 2, bc-audit-tests-and-ci 2, bc-prototype 2, **bc-naming-things 3**, bc-using-git-worktrees 3, bc-dispatching-parallel-agents 3, bc-swarm 3, bc-explain-visually 3, bc-idea-to-draft 3.
- Not real zeros: bc-agent-reflect is an alias of bc-self-improve, which has 5 reads and 36 slash injections. bc-drain-issues and bc-pipeline-to-done are aliases of bc-ready-to-done.
- **Rare parent-only skills (expected):** obsidian, json-canvas, omarchy, seo, teach, council-*, to-spec/to-tickets, wiki-maintain, finishing-branch.
- **Should apply often but are near zero (inferred):** bc-security-audit (0), bc-naming-things (3), bc-unslop (1), bc-find-bugs (1), bc-plain-language (10), bc-performance-guardrails (23), bc-codebase-design (27). bc-tdd, by contrast, is read in 788 sessions.

## Measured: per role (child runs, 14 days)
| role | runs | had skills list | read ≥1 handed skill | read ≥1 skill NOT handed | handed but unread |
|---|---|---|---|---|---|
| worker | 234 | 222 | 157 (67%) | 169 | ladder 122, tdd 105 |
| bc-drain-worker | 436 | 59 (skills come by task line) | 214 (49%) | 268 | safe-runs 19, ladder 14, prompting-agents 13 |
| reviewer | 192 | 180 | 69 (36%) | 14 | **bc-code-review 120 of 180** |
| re-reviewer | 41 | 41 | 41 (100%) | 35 | — |
| planner | 2 | 0 | 0 | 2 (read prd-drafting, plan-slicing by name) | — (runs predate the override) |
| routine-worker | 0 identified | | | | |
| oracle | 0 identified | | | | |
| unknown | 1,219 | 413 | 415 | 405 | code-review 136, ladder 100, tdd 69 |

Within the worker rows, each default skill was read in only about half the runs that were handed it: bc-tdd 116 read, 105 not; bc-minimal-solution-ladder 99 read, 122 not.

**(b) "mentioned only inside another skill":** this can't be measured directly, because logs do not record why a file was read. The proxy is "read, but neither listed nor named in the task". Top proxy hits: bc-owner-notes (worker 149, drain-worker 117, unknown 312; most likely reached through AGENTS.md or project context rather than another skill), bc-codebase-docs (drain-worker 103), bc-safe-runs, bc-diagnosing-bugs (drain-worker 45). This shows that reference-by-name does work for a handful of skills. It says nothing about the mentioned skills that were never read.

## Measured: companion files (sessions opening a non-SKILL.md file vs SKILL.md)
bc-ready-to-done (drain/pipeline aliases): review-contract.md 788+146 and execute-issue.md 382+333, against SKILL.md 14+64+9. Children go straight to the contracts. bc-minimal-solution-ladder: simplification.md 407 vs SKILL 600. bc-code-review: review-loops.md 251 vs 573. bc-tdd: properties.md 245, formal.md 228, mocking.md 18, refactoring.md 5, tests.md 4, vs 788. bc-safe-runs: 41 vs 734. bc-design: 89 vs 83.

## Blind spots, worst first
1. **Reviewers mostly skip their review skill.**
   - What is missed: bc-code-review.
   - Who misses it: `reviewer` children.
   - Evidence: listed in 180 runs, read in 60; 120 runs reviewed without opening it. The default is `agentOverrides.reviewer.skills ['bc-code-review']` in settings.json. Delivery is a list entry plus location, never the text (agents.md:630).
   - Smallest fix: one task or role-prompt line: "Read bc-code-review SKILL.md before reviewing."
2. **Worker defaults are read about half the time.**
   - What is missed: bc-tdd and bc-minimal-solution-ladder.
   - Who misses it: `worker`.
   - Evidence: of 222 runs with the list, tdd went unread in 105 and the ladder in 122.
   - Smallest fix: same as #1. A mandatory first-read line in the worker prompt, or give it to pi-subagents as a skill marked must-read.
3. **Security, naming and anti-slop disciplines reach nobody.**
   - What is missed: bc-security-audit, bc-naming-things, bc-unslop, bc-find-bugs.
   - Who misses it: every role and every parent.
   - Evidence: these skills were opened in 0, 3, 1 and 1 sessions out of 4,101.
   - Smallest fix: add bc-naming-things to the worker and planner defaults, and add a security line to the reviewer default or to bc-code-review, after checking whether that edge already exists.
4. **The design and architecture disciplines are thin.**
   - What is missed: bc-codebase-design and bc-performance-guardrails.
   - Who misses it: workers. Only oracle and planner have bc-codebase-design by default, and neither role ran in the window (oracle 0, planner 2).
   - Evidence: bc-codebase-design was read in 27 sessions and bc-performance-guardrails in 23.
   - Smallest fix: the decision already planned in item 321 (bc-codebase-design in builder packets). Consider guardrails as well.
5. **Drain children get no skills list at all.**
   - What is missed: their skills are delivered only by task text.
   - Who misses it: bc-drain-worker, bc-drain-reviewer, bc-drain-planner and bc-drain-auditor. Their agent files have `inheritSkills: false` and no `skills:` line (`~/.pi/agent/agents/bc-drain-worker.md`).
   - Evidence: only 59 of 436 drain-worker runs carried an `<available_skills>` block, and only 49% read any skill they were handed.
   - Smallest fix: a `skills:` frontmatter line in each bc-drain-* agent.
6. **The new planner role has no evidence yet.**
   - Evidence: only 2 planner runs, both before the override. They found prd-drafting and plan-slicing by name.
   - Smallest fix: re-measure after a week.
7. **Plain-language reaches almost no one.**
   - What is missed: bc-plain-language. Only ui-designer has it by default.
   - Who misses it: parents writing to the owner, and docs writers.
   - Evidence: read in 10 sessions.
   - Smallest fix: add it to the defaults of the roles that write prose for the owner.
8. **SKILL.md entry files are bypassed for companion contracts (inferred risk).**
   - What is missed: any rule that lives only in the SKILL.md entry file.
   - Who misses it: children that go straight to the companion contracts.
   - Evidence: bc-ready-to-done contracts were opened about 1,600 times against 87 SKILL.md reads.
   - Smallest fix: check that each contract is self-sufficient, or link back to SKILL.md.
9. **Parent use of slash-only workflows is invisible to read counts.**
   - Evidence: brainstorming and subagent-driven-development show 0 reads but some injections.
   - Smallest fix: count `<skill name=` injections as usage in any future metric.

## Limits and what I did not check
- I checked only 14 days and only Pi logs. Claude Code, OpenCode, Codex and Grok sessions were not scanned.
- Reads through `rg`, `grep`, `python` or the qmd search would be missed. Bash reads count only for `cat`, `sed`, `head`, `tail`, `less` and `bat`.
- 1,219 children have no known role. The pressure-test sandboxes inside them inflate the bc-tdd, ladder and code-review counts.
- I did not check whether skills were *followed*, only whether they were opened.
- Slash injections were counted as occurrences, not per session, and I did not attribute them to roles.
- I did not read the skill bodies, so I don't know which skills mention which others. Item (b) is a proxy.
- I did not check the defaults of routine-worker, post-review-patcher and fix-verifier, because none or few of their runs were identified.
- I did not check forked children (`context: fork`), which receive the parent's full skill catalog.
