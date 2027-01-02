# Graph scout: the public repo's own gaps in how skills reach agents

Scope: `~/Projects/agent-concepts`, read-only. "Measured" = a command or quoted line below. "Inferred" = my judgment.

Commands run (from the repo root):
- `python3 scripts/lint.py` (exit with warnings, 58 WARN lines; none about load pointers except 3 moment-trigger warnings)
- Python over `concepts/relationships.json` (`edges[].from/to/relation`) + every `concepts/*/body/**/*.md`: incoming edges per concept, text mentions with no edge, and a wider pointer regex (`run|follow|use|load and follow|pass|see|read` + `` `bc-x` ``) against `loads` edges
- `concepts/public-skills.json` "needs" lookup; description word/char counts from each `body/SKILL.md` frontmatter

## Top 10 blind spots, worst first

### 1. Drain builders are told to load skills their install pack does not contain
- **Missed:** `bc-diagnosing-bugs`, `bc-optimize-code`, `bc-minimal-solution-ladder`, `bc-codebase-design` (and `bc-draft-to-ready` for the planner) are absent from the `bc-ready-to-done` install pack.
- **Who:** a stranger who installs `bc-ready-to-done` alone, and their `bc-drain-worker` / `bc-drain-planner`. All four shipped roles have `inheritSkills: false` (`concepts/bc-ready-to-done/body/agents/bc-drain-*.md:7`) and **no `skills:` default**, so the only skills they get are the ones the driver passes.
- **Evidence (measured):**
  - `public-skills.json` needs for `bc-ready-to-done`: `['bc-code-review','bc-codebase-docs','bc-durable-subagents','bc-performance-guardrails','bc-safe-runs','bc-tdd']`.
  - `bc-ready-to-done/body/SKILL.md:52`: "pass the worker disciplines explicitly (`bc-minimal-solution-ladder` and `bc-safe-runs` on every implementation packet, plus `bc-tdd`, `bc-diagnosing-bugs`, and/or `bc-optimize-code` where applicable); explicitly pass `bc-draft-to-ready` and `bc-safe-runs` to `planner`".
  - `execute-issue.md:21` "load and follow the repo-available `bc-diagnosing-bugs`" (edge: NONE); `:27` "load and follow `bc-optimize-code`" (edge: NONE); `:19` ladder (edge is `depends_on_contract`, not `loads`).
- **Smallest fix:** add `loads` edges `bc-ready-to-done → bc-diagnosing-bugs, bc-optimize-code, bc-minimal-solution-ladder, bc-draft-to-ready`; regenerate `--write-public-skills`.

### 2. Plan-execution paths outside the drain never hand builders the coding disciplines
- **Missed:** `bc-tdd`, `bc-codebase-design`, `bc-diagnosing-bugs`, `bc-naming-things` (and, for executing-plans, the ladder).
- **Who:** implementers dispatched by `bc-subagent-driven-development`, the session running `bc-executing-plans`, and the plans `bc-writing-plans` produces. With `inheritSkills` off (owner decision), a `worker` gets only what the packet names.
- **Evidence (measured):** every `bc-*` name in those bodies:
  - `bc-executing-plans`: only `bc-finishing-development-branch`, `bc-safe-runs`
  - `bc-subagent-driven-development`: `bc-code-review`, `bc-dispatching-parallel-agents`, `bc-durable-subagents`, `bc-minimal-solution-ladder` (one line, `SKILL.md:58`), `bc-safe-runs`
  - `bc-writing-plans`: `bc-naming-things`, `bc-safe-runs`
  - None of them mentions `bc-tdd`. Its only `loads` callers are `agent-kernel`, `bc-ready-to-done`, `bc-swarm` and `bc-code-review`, and the kernel is optional (per requirements of work item 321).
- **Smallest fix:** one packet line in `bc-subagent-driven-development` (and the equivalent line in `bc-executing-plans`) that mirrors `bc-ready-to-done:52`'s worker skill list, plus `loads` edges.

### 3. The lint load check misses most real phrasings
- **Measured:** `scripts/public_skills.py:26` matches only ``(load|invoke)\s+(the\s+)?`/?bc-x` ``. My wider regex found pointers with **no edge at all** that the lint does not report:
  - `bc-to-tickets/body/SKILL.md:15` "Run `/bc-plan-slicing`". The pack for `bc-to-tickets` is **empty**, so a stranger's `/bc-to-tickets` cannot slice.
  - `bc-to-spec/body/SKILL.md:15` "Run `/bc-prd-drafting`" (321 adds this edge) and `:21` "Run `/bc-to-tickets`" (not planned).
  - `bc-prd-drafting/body/SKILL.md:16` "Run `/bc-codebase-design`" (321 adds this edge).
  - `bc-tdd/body/SKILL.md:104` and `refactoring.md:7` "run/see `/bc-codebase-design`" (321 adds this edge).
  - `bc-improve-codebase-architecture/body/SKILL.md:63` "run `bc-grilling`".
  - `bc-setup-project/body/SKILL.md:163` "use `/bc-prototype`".
  - `bc-subagent-driven-development:50` "use `bc-dispatching-parallel-agents`".
  - `bc-swarm:48` "use `bc-subagent-driven-development`".
  - `bc-ready-to-done` `execute-issue.md:19,21,27`, `review-contract.md:49` and `architecture-observation.md:3`.
  - It also skips "load and follow the repo-available `x`", because words come between "load" and the name.
- **Also measured:** many "follow `bc-domain-modeling`" pointers (`bc-prd-drafting:43`, `bc-plan-slicing:60`, `bc-tdd:162`, `bc-diagnosing-bugs:89`, `bc-handoff:115`, `bc-idea-to-draft:94`, `bc-setup-project:65`, `bc-improve-codebase-architecture:87`) have only non-`loads` edges. So `bc-domain-modeling` is not in those packs.
- **What lint does catch:** the literal "load `x`"/"invoke `x`" form, plus moment triggers ("before planning", "When planning"; 3 warnings: `bc-file-findings:14,18`, `bc-find-bugs:85` need edges from `bc-draft-to-ready`).
- **Smallest fix:** widen `_LOAD_REFERENCE` to `(load|invoke|run|use|follow)(\s+and\s+follow)?(\s+the)?(\s+repo-available)?` in public_skills.py. Then triage each hit: either add a `loads` edge, or reword the line to "see" (a contrast, not a load).

### 4. `bc-codebase-design` has no `loads` caller today; after 321, the drain builder still does not get it
- **Measured:** its incoming edges are only `depends_on_contract` (from the ladder and from improve-architecture), and its pack entry is `[]` with no needs. `review-contract.md:49` gives reviewers its vocabulary without an edge. `SKILL.md:52` passes builders the ladder, safe-runs and tdd, but not codebase-design. The 321 plan itself says (`plan.md:107`): "The new `loads` edges change install packs, not role skill lists."
- **What remains after 321:**
  - the builder packet list in `bc-ready-to-done/body/SKILL.md:52`, which the owner already decided to change but which is not yet in this repo's text;
  - the `bc-subagent-driven-development` / `bc-executing-plans` packets (#2);
  - the `bc-ready-to-done → bc-codebase-design` `loads` edge for the review contract.
- **Smallest fix:** add `bc-codebase-design` to the `:52` worker list and to the edges.

### 5. Shipped drain roles carry no default skills, unlike the owner's private planner role
- **Measured:** `grep '^skills:'` over `concepts/bc-ready-to-done/body/agents/*.md` returns nothing. Each file has `inheritSkills: false`.
- **Inferred:** every skill reaches a drain job only through driver prose. A stranger who launches `bc-drain-worker` by hand (or a driver that drops a clause) gets zero disciplines. The owner gave his private `planner` role four defaults; the public `bc-drain-planner` has none.
- **Smallest fix:** add `skills:` frontmatter to `bc-drain-worker` (ladder, safe-runs, tdd, codebase-design) and to `bc-drain-planner` (draft-to-ready, safe-runs). Packets can then add skills rather than restate the list.

### 6. Rules that only apply at another skill's moment, and that skill never names them
- **`bc-security-audit` at review:** `bc-code-review` Standards lists "security" (`SKILL.md:19`) but never names `bc-security-audit`. The only `loads` caller is `bc-council-audit-security`. A diff that touches auth or input handling is reviewed without the audit's guidance.
- **`bc-performance-guardrails` at review/build:** loaded only by `bc-ready-to-done` "fixing a … regression". `bc-code-review` does not mention it, so a diff that weakens a guardrail check is not flagged by name.
- **`bc-diagnosing-bugs`:** its only edge is a `hands_off` from `bc-tdd` (no `loads`); `bc-ready-to-done` points at it without an edge (#1). Outside the drain, only its description reaches it.
- **`bc-codebase-docs`:** loaded at review and in the drain, but not by `bc-executing-plans`, `bc-subagent-driven-development` or `bc-finishing-development-branch`, where docs drift when the change lands.
- **`bc-file-findings`:** lint itself warns that `bc-draft-to-ready` owns the "before planning" moment without an edge (see #3).
- **Smallest fix:** one sentence each in the `bc-code-review` Standards paragraph (security: load `bc-security-audit` guidance mode on trust-boundary diffs; perf: load `bc-performance-guardrails` when a guardrail check changes), plus edges; and the three edges lint asks for.

### 7. Skills reachable only by description, and the situations an agent would miss
- **Measured:** these have zero incoming edges and are mentioned by no other body: `bc-audit-tests-and-ci`, `bc-brainstorming`, `bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-find-bugs`, `bc-design-powerful-simplicity`, `bc-handoff`, `bc-json-canvas`, `bc-obsidian-*`, `bc-self-improve`, `bc-seo`, `bc-usability-testing` (`bc-continue-work-sequence` is `deployed: no`).
- **Inferred misses:**
  - `bc-brainstorming`: an agent asked to "add X" where X is undesigned tends to start coding. The description is a good trigger, but nothing in `bc-draft-to-ready`/`bc-idea-to-draft` routes there.
  - `bc-audit-tests-and-ci`: "the gate is slow" or "CI keeps failing" would not obviously trigger an *audit*.
  - `bc-handoff`: compaction or a context limit is the real moment. Its 89-word description names it, but no kernel or durability line points to it.
  - `bc-self-improve`: user-invoked by design; fine.
  - Council-* and opt-in ones: user-invoked by design; fine.
- **Smallest fix:** a `hands_off` line from `bc-idea-to-draft` and `bc-draft-to-ready` to `bc-brainstorming` for undesigned ideas, and from `bc-safe-runs`/`bc-performance-guardrails` to `bc-audit-tests-and-ci` for slow gates.

### 8. Near-duplicate descriptions that compete
- **Measured:**
  - `bc-to-tickets`: "Break a plan, spec, or PRD into independently-grabbable GitHub issues using tracer-bullet vertical slices."
  - `bc-plan-slicing`: "Break a plan, spec, or PRD into independently-grabbable vertical tracer-bullet slices … Use when splitting resolved work into agent-ready tickets."
  - `bc-to-spec` vs `bc-prd-drafting`: both say "synthesize, no interview" from the current conversation.
  - `bc-writing-plans` vs `bc-prd-drafting` vs `bc-plan-slicing`: all three turn "resolved" work into a plan.
  - `bc-executing-plans` vs `bc-subagent-driven-development`: both "executing a written implementation plan in the current session".
- **Inferred:** in a work-item project, `/bc-to-tickets` can win and publish GitHub issues instead of work items. And because of #3 it cannot even load the slicer.
- **Smallest fix:** `bc-plan-slicing` should drop "tickets" and say "not for publishing". `bc-to-tickets` should say "GitHub-issue projects only; work-item projects use bc-draft-to-ready". `bc-executing-plans` should name its difference ("no subagents").

### 9. Description size: the ladder is at the spec cap, and 321 will extend it
- **Measured:** the `bc-minimal-solution-ladder` description is **1017 characters** (the Agent Skills spec cap is 1024). 321 step 7 rewords it, and 321 steps 6–9 and 12 extend `bc-codebase-design`'s description from 259 chars. Other long ones: `bc-draft-to-ready` 143 words, `bc-design` 100.
- **Vague or broad:** `bc-security-audit` ("Use for security questions, source security review…", 24 words) names no code moment such as "auth, input parsing, secrets, permissions". `bc-codebase-design` triggers on "designing … a module's interface". An agent fixing a bug or adding a field would not see that as "designing".
- **Smallest fix:** a lint WARN at >900 chars of description; move the ladder's "ponytail/yagni" synonyms into the body. Give `bc-security-audit` concrete code triggers.

### 10. Companion-file moments: mostly fine, with two lists that are just links
- **Measured:**
  - `bc-ready-to-done/body/SKILL.md:35-39` "Use these detailed contracts when entering their phases:" (moment stated once for the list; acceptable).
  - `bc-seo/body/SKILL.md:220` "Read only the playbooks relevant to the diagnosis:" (acceptable).
  - `bc-tdd` names a moment for every companion (`:20,:88,:92,:96,:125,:153`).
  - `bc-design/SKILL.md:39` links `principles.md` mid-rule with no moment ("Judge the whole grouping ([principle 9](principles.md))").
- **Inferred:** low risk. Only the `bc-design` inline link lacks a trigger.

## Coding-discipline table (who `loads` it, at what moment; measured from relationships.json)

| Skill | `loads` callers (moment) | Other edges / text-only | Not reached at |
|---|---|---|---|
| bc-codebase-design | **none** | depends_on_contract: ladder, improve-architecture. Text, no edge: prd-drafting:16, tdd:104, ready-to-done review-contract:49/execute-issue:19 | every builder packet; review (321 adds code-review, tdd, prd-drafting) |
| bc-minimal-solution-ladder | code-review (Standards), prompting-agents (before a rule), draft-to-ready (weighing items) | depends_on_contract: ready-to-done, SDD (before handoff). Kernel text, no edge | ready-to-done pack (#1), executing-plans |
| bc-tdd | kernel (new tests), ready-to-done (feature work), swarm (code packets), code-review (reviewing tests) | many contracts | SDD, executing-plans, writing-plans (#2) |
| bc-code-review | draft-to-ready (plan check), SDD (blocking review), ready-to-done (review scope/plan check) | self-improve hands_off | executing-plans; tdd/formal.md:62 text only |
| bc-diagnosing-bugs | **none** | tdd hands_off; ready-to-done text, no edge | everywhere except by description |
| bc-naming-things | brainstorming, draft-to-ready, writing-plans, setup-project (new names) | none | review (renames in a diff) |
| bc-codebase-docs | ready-to-done, code-review (diff touches docs) | explain-visually contract | executing-plans, SDD, finishing-branch |
| bc-performance-guardrails | ready-to-done (perf regression fix) | setup-project and audit-performance hands_off; optimize/diagnosing contracts | code-review |
| bc-guardrails | does not exist (only bc-performance-guardrails) | — | — |
| bc-security-audit | council-audit-security only | find-bugs hands_off; prompting-agents contract | code-review, planning |
| bc-optimize-code | **none** | guardrails and audit-performance hands_off; ready-to-done text, no edge | drain pack (#1) |
| bc-safe-runs | 20 callers (tests, scratch, worktrees, workers) | kernel hands_off | well covered |

## What remains after work item 321
321 adds `loads` into `bc-codebase-design` from `bc-code-review`, `bc-tdd` and `bc-prd-drafting`, plus `bc-to-spec → bc-prd-drafting` and ladder → codebase-design. Still open:
- #1 (drain pack and edges);
- #2 (SDD and executing-plans packets);
- #4 (the builder packet list at `bc-ready-to-done:52` and the review-contract edge);
- #3 for every other phrasing;
- `bc-to-tickets → bc-plan-slicing`;
- `bc-to-spec → bc-to-tickets`;
- the ladder description cap (#9).

## What I did not check
- Owner-private overlays/roles (`~/.config/agent-concepts/overlays/*`, `~/.pi/agent/agents/`), and whether the overlay for `bc-ready-to-done` already passes `bc-codebase-design`.
- Actual runtime skill discovery or truncation in each harness; the 1024 cap is the spec's, not measured in a harness.
- Session logs, i.e. whether agents actually picked any of these skills.
- `RELATIONSHIPS.md` generated views; the alias skills (`bc-triage`, `bc-ui-design`, `bc-plan-to-pipeline`, `bc-pipeline-to-done`, `bc-delegate-investigation`).
- Every companion file line by line (I used a heuristic grep).
