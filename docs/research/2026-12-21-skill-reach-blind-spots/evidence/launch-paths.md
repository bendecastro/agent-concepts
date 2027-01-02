# Skill blind spots by launch path: what each agent gets on this machine

Read-only scout, 2026-12-21. "Measured" = command output or quoted line. "Inferred" = my reasoning, not checked by a run.

## Launch-path map (measured)

**How Pi children get skills.** Every role on this machine has `inheritSkills: false`: all 19 files in `~/.pi/agent/agents/*.md` and all 13 packaged roles in `~/.pi/agent/npm/node_modules/pi-subagents/agents/`. No role file has a `skills:` frontmatter line, so the only defaults are `subagents.agentOverrides.<role>.skills` in `~/.pi/agent/settings.json`. pi-subagents docs (`docs/agents.md:403`) say: "Custom agents start with a clean system prompt … They do not automatically inherit … discovered skills catalog". On `:488`, `skills` "Selects specific skills for the child, regardless of `inheritSkills`".

| Role | Default skills (settings.json) | All resolve under `~/.pi/agent/skills/`? |
|---|---|---|
| worker | bc-minimal-solution-ladder, bc-tdd | yes |
| routine-worker | bc-tdd | yes |
| post-review-patcher | bc-minimal-solution-ladder, bc-tdd | yes |
| planner | bc-prd-drafting, bc-plan-slicing, bc-minimal-solution-ladder, bc-codebase-design | yes |
| reviewer / fix-verifier | bc-code-review | yes |
| re-reviewer | bc-code-review, bc-minimal-solution-ladder | yes |
| oracle | bc-codebase-design, bc-diagnosing-bugs | yes |
| researcher | bc-research | yes |
| ui-designer | bc-ui-design, bc-minimal-solution-ladder, bc-diagnosing-bugs, bc-plain-language | yes |
| **locator** | **bc-qmd** | **NO: no `bc-qmd` folder anywhere** |
| scout | `[]` (explicitly empty) | n/a |
| delegate, evidence-auditor, claude-code*, codex-exec*, cursor-agent* | none | n/a |
| bc-drain-auditor/-worker/-planner/-reviewer | none (no override, no frontmatter) | n/a: the pipeline is meant to pass them per launch |
| bc-triage, bc-evidence-classifier, bc-mechanical-config-editor, bc-visual-iterator | none | n/a |
| council-claude/-gemini/-gpt | none; council-gemini's prompt lists skill *paths* (`agents/council-gemini.md:19`) | n/a |

**Other harnesses (directory counts measured; behaviour unverified):** `~/.agents/skills` has 132 entries (the shared bus), `~/.claude/skills` 136, `~/.pi/agent/skills` 133, `~/.codex/skills` 7 (omarchy only), `~/.config/opencode/skills` 1 (`frontend-design`), and `~/.grok/skills`, `~/.gemini/skills`, `~/.config/muse/skills` 0 each. Grok, OpenCode and Muse read the bus according to `docs/guides/harnesses.md:57`. Codex and Gemini get skills only through AGENTS.md or a bootstrap prompt (`harnesses.md:54,58`). Claude Code subagents in `~/.claude/agents/` carry `skills:` lists (below).

## Top blind spots, worst first

1. **Pipeline builder is told to "load" skills it is never handed.**
   - What is missed: bc-codebase-design, bc-codebase-docs and bc-performance-guardrails reach the builder by name only, never by path or skill list.
   - Who misses it: `bc-drain-worker`, the builder in every drain.
   - Evidence: `bc-ready-to-done/body/execute-issue.md:19` says "use `bc-codebase-design` vocabulary"; `:23` says "load `bc-performance-guardrails`"; `:29` says "follow the repo-available `bc-codebase-docs`". The pass list in `SKILL.md:52` hands the builder only "`bc-minimal-solution-ladder` and `bc-safe-runs` … plus `bc-tdd`, `bc-diagnosing-bugs`, and/or `bc-optimize-code`". The role has no defaults and `inheritSkills: false`.
   - Inferred: a bare name with no path and no skill-list entry can't be found by a child (see #4). Item 321 plans to add bc-codebase-design; the other two stay missing.
   - Fix: add bc-codebase-docs and bc-performance-guardrails (when applicable) to the `SKILL.md:52` pass list, or write absolute paths into execute-issue.md.

2. **The locator's only default skill does not exist, and the routing table points at the same missing file.**
   - What is missed: bc-qmd, both as the locator's default and as the routing line for wiki/notes lookups.
   - Who misses it: every `locator` launch, plus any scout or locator given that routing line.
   - Evidence: `agentOverrides.locator.skills = ['bc-qmd']`. `ls ~/.pi/agent/skills/bc-qmd` gives "No such file or directory". It is also absent from `~/.agents/skills`, `~/.config/agent-concepts/concepts/` and `concepts/`. `pi-subagent-routing/SKILL.md:28` says "Read ~/.pi/agent/skills/bc-qmd/SKILL.md and search with qmd".
   - Fix: restore or rename the skill, or remove it from both places.

3. **Ordinary swarm and SDD workers don't get bc-safe-runs.**
   - What is missed: the storage and temp-file discipline (bc-safe-runs) on every launch outside the drain.
   - Who misses it: `worker`, `routine-worker` and `post-review-patcher` launches from bc-swarm, bc-subagent-driven-development and bc-dispatching-parallel-agents.
   - Evidence: no role default contains bc-safe-runs (table above), and it has no line in the routing table (`pi-subagent-routing/SKILL.md:23-29`). Only the drain passes it (`SKILL.md:52-56`).
   - Fix: add bc-safe-runs to the worker-family defaults, or add a routing-table line for it.

4. **Pointers that name a skill without a path, inside child-facing text.**
   - What is missed: any skill a packet or skill body names only as "load `bc-x`".
   - Who misses it: every child whose skill list lacks that skill.
   - Evidence: the docs say a child gets only its listed skills as `<location>` entries (`pi-subagents/docs/agents.md:654-667`). `bc-durable-subagents/pi.md:42` already requires "`Read and follow <resolved installed SKILL.md path(s)>`". In contrast, `execute-issue.md:19-31` and `review-contract.md` name skills without paths.
   - Inferred: grep found no skill-path guidance in bc-swarm, bc-subagent-driven-development, bc-dispatching-parallel-agents or bc-executing-plans (`grep -rnE 'skill:|SKILL\.md'` returned nothing). Those skills rely on the parent remembering `pi.md:42`.
   - Fix: a lint warning for child-facing files (execute-issue.md, review-contract.md, role prompts) that name a `bc-*` skill with no path.

5. **Coding skills with no role default, no routing line and no pipeline pass.**
   - What is missed (measured by set difference): bc-security-audit, bc-find-bugs, bc-naming-things, bc-domain-modeling, bc-guardrails, bc-unslop, bc-audit-tests-and-ci, bc-design-powerful-simplicity, bc-using-git-worktrees.
   - Who misses it: every child, because no default, routing line or pipeline pass names these skills. Only a parent session that reads its own catalog sees them.
   - Fix: decide per skill whether it is child-facing. If it is, add a routing-table line or a role default.

6. **Routing-table skills depend on the parent's memory.**
   - What is missed: bc-diagnosing-bugs (worker/scout), bc-codebase-docs, bc-codebase-design (worker, reviewer) and bc-minimal-solution-ladder (reviewer, fix-verifier, routine-worker) all arrive only by a hand-added line.
   - Who misses it: those roles, whenever the parent forgets the line.
   - Evidence: `pi-subagent-routing/SKILL.md:21` says "go into the task as one line, only when the task fits". The same skill records children opening these files "in 0 to 12% of launches".
   - Fix: none cheap. Either accept it, or make the defaults wider (owner trade-off).

7. **A launch `skill:` silently replaces the role defaults.**
   - What is missed: the role's default skills, such as the worker's tdd and ladder.
   - Who misses it: any launch that passes its own `skill:` list without repeating the defaults.
   - Evidence: `bc-durable-subagents/pi.md:40` says "A launch's `skill` list replaces the role's default skills". The routing skill says the same (`:20`).
   - Conflict: the routing skill says an unresolved name "is dropped without a warning", but pi-subagents docs say "Missing skills do not fail execution. The result summary shows a warning." (`docs/agents.md:672`). One of them is stale; unverified which.
   - Fix: reconcile the wording; consider a pi extension that merges defaults with launch skills.

8. **Claude Code subagents drift from the Pi roles.**
   - What is missed: the planner's four skills, and the current UI skill for ui-designer.
   - Who misses it: Claude Code's `planner` (`~/.claude/agents/planner.md`), which has no `skills:` line, and Claude Code's `ui-designer`.
   - Evidence: Pi's planner has four skills, so the owner's decision was applied to Pi only. Claude's ui-designer lists `bc-design`, while Pi's has `bc-ui-design`. scout, locator and delegate have no skills in Claude either.
   - Fix: sync `~/.claude/agents/*.md` skills with `agentOverrides`, or generate one from the other.

9. **Codex and Gemini see almost none of the skills.**
   - What is missed: all corpus skills except the omarchy ones.
   - Who misses it: Codex and Gemini sessions, and Codex subagents.
   - Evidence: `~/.codex/skills` holds only 7 omarchy skills, and `~/.gemini/skills` is empty. harnesses.md:54 says Codex gets skills through "AGENTS.md reference or manual bootstrap", and harnesses.md:58 says the same for Gemini.
   - Unverified: whether Codex now reads `~/.agents/skills` natively.
   - Fix: verify that, then deploy or document it.

10. **Drain auditor and code-review reviewer start with no skills by design.**
    - What is missed: no skill at start; they rely on review-contract.md text.
    - Who misses it: the drain auditor, and the code-review `bc-drain-reviewer`.
    - Evidence: `SKILL.md:52` says "auditor and code-review `reviewer` jobs get no skills up front".
    - Inferred: this is low risk if review-contract.md is copied into the packet. It is a blind spot only when that copy is incomplete.

## Also noted
- `bc-drain-issues` is an alias symlink to the same body as `bc-ready-to-done` (measured with `readlink`). The unprefixed aliases (`tdd`, `code-review`, …) point at the same bodies and declare `name: bc-tdd`. Whether Pi deduplicates these in the parent's catalog is unverified.
- `bc-continue-work-sequence` is `deployed: no`, so no harness sees it.

## Not checked
- Live launches: no child was run to confirm which skills it actually received or whether the missing-skill warning appears.
- Project-level `.pi/settings.json` overrides in other repos.
- Inside Claude Code, Grok, OpenCode and Muse: whether their subagents see skills.
- The full text of bc-council-mode and bc-council-chain packets (grep only).
- review-contract.md in full.
- `agentOverridesByProvider` and the mirror extension `bc-subagent-role-mirrors.ts`.
