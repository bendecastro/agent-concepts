# Does wording decide whether a child opens its skill? (read-only scout, 2026-12-21)

## Short answer
- **Model is the strongest signal.** In the same roles, GPT children open their handed skill almost every time. Opus children mostly do not.
  - `reviewer`: Opus 42/174 (24%), GPT 15/15 (gpt-6.3-astra 14/14, gpt-6.2-sol 1/1), Fable 3/3.
  - `re-reviewer` ran only on GPT (41/41). So the 41/41 vs 60/180 contrast is mostly a model contrast, not a role-prompt contrast.
- **Wording matters a lot for Opus.** Among Opus reviewers:
  - the task named `bc-code-review`: opened in 38/70 (54%);
  - the task did not name it: opened in 4/104 (4%);
  - the task gave the SKILL.md path: opened in 14/18 (78%).
  - GPT reviewers opened the skill whether or not it was named: 8 of their 15 tasks did not name it, and all 15 opened it.
- **The role prompt does not explain the difference.** Reviewer and re-reviewer receive the same pi-subagents skill block, word for word: "Use the read tool to load a skill's file when the task matches its description." Neither role's own text mentions skills.
- **Task fit explains little.** In 26 sampled not-opened reviewer runs, about 19 were plain diff or plan reviews where the skill applied.
- **What the data cannot separate:**
  - Model and workflow are confounded: re-reviewer is GPT-only, and GPT reviewer runs cluster on 12-14, 12-15 and 12-20.
  - Many tasks point to a task file (32/192 reviewer tasks), and I did not read those files.
  - Naming the skill also correlates with which parent workflow wrote the packet (inferred).

## 1. Role prompt wording
- **reviewer:** two prompt versions in the window.
  - Version ef2305 (12 runs, from 2026-12-07) has no skills block at all. It opened the skill 0/12.
  - Version b77a5c (180 runs, from 2026-12-08 05:12) is identical to ef2305 plus the standard skills block. A unified diff shows only these lines added.
  - The reviewer body itself mentions only "Read the relevant files first, and the plan and progress when the task supplies them."
- **re-reviewer:** two body versions in the window.
  - fd34a6, 26 runs, from 2026-12-09: "You are a disciplined re-review subagent…"
  - e85c6a, 15 runs, from 2026-12-14: "You are a fresh, independent re-reviewer…"
  - Neither version mentions skills or reading a skill. Both opened at 100%.
- **The skills block is identical in both roles** (it is pi-subagents text):
  > The following configured skills are available to this subagent.
  > Use the read tool to load a skill's file when the task matches its description.
  > When a skill file references a relative path, resolve it against the skill directory …
  - The `bc-code-review` description is the same in both: "Review a diff or completed change for independent Spec fidelity and Standards quality; …".
  - The only difference is that re-reviewer also lists `bc-minimal-solution-ladder`. Its description says "Use on any coding task … reviewing …".
- **Conclusion:** no role-prompt wording that differs between the roles mentions skills. The role-prompt explanation is not supported.

## 2. Task packet wording
Each row gives counts for the opened group and the not-opened group. Each count is out of that group's denominator.

| feature in task text | reviewer all, opened (n=60) | reviewer all, not opened (n=132) | Opus reviewer, opened (n=42) | Opus reviewer, not opened (n=132) |
|---|---|---|---|---|
| names `bc-code-review` / `code-review` | 48 | 32 | 38 | 32 |
| gives the `code-review/SKILL.md` path | 14 | 4 | 14 | 4 |
| verb + skill ("read/load/use/follow … code-review") | 27 | 20 | 21 | 20 |
| names review-loops.md | 4 | 2 | 4 | 2 |
| names review-contract / contract.md | 3 | 13 | 2 | 13 |
| opens with "First read ~/Sync/CONFIG/ben-preferences.md" | 24 | 97 | 24 | 97 |
| mentions pipeline | 7 | 27 | 5 | 27 |
| mentions swarm | 39 | 72 | 26 | 72 |
| mentions diff | 36 | 81 | 24 | 81 |
| plan review (plan.md / PRD / slices) | 22 | 22 | 16 | 22 |
| pointer to a task or packet file | 4 | 28 | – | – |
| median task length (chars) | 1796 | 1682 | 2001 | 1682 |

Conditional rates for Opus reviewers only:

| task wording | opened |
|---|---|
| names the skill | 38/70 |
| does not name it | 4/104 |
| gives the SKILL.md path | 14/18 |
| names it with a verb, no path | 20/40 |
| names it with no verb and no path (e.g. "review (bc-code-review: Spec fidelity and Standards)") | 4/12 |
| had the skills list | 42/162 |
| had no skills list | 0/12 |

- The ben-preferences opener and pointer-to-task-file packets lean toward the not-opened group.
  - Inferred: these are drain and pipeline packets, whose rules point to `review-contract.md` instead.
- **re-reviewer (all GPT, 41/41 opened):** the task names the skill in only 7/41, gives the path in 4/41 and has a read verb in 1/41. So GPT opened it without being told.
- **bc-drain-reviewer:** no skills list in most runs (64/425 had one), so it is a cleaner same-packet comparison across models.
  - Opus opened code-review SKILL.md in 39/306.
  - gpt-6.3-astra opened it in 70/99. Only 23 of those 70 tasks named the skill.
  - gpt-6.2-astra opened it in 0/20 (all on 2026-12-12; they read almost nothing, 2/20 read any skill file).
  - Opus drain reviewers mostly read `bc-drain-issues/review-contract.md` (158) or `bc-pipeline-to-done/review-contract.md` (36) instead, plus `review-loops.md` (27).

Typical openings, Opus reviewer, opened:
- "Read first: /home/ben/Sync/CONFIG/.pi/agent/skills/bc-code-review/SKILL.md (the section 'Independent check before plan handoff'…"
- "Independent check before plan handoff for bc-draft-to-ready. Read bc-code-review. Review plans in …"
- "Load the `bc-code-review` skill. Review the diff ~/.local/state/bc-swarm/2…"

Typical openings, Opus reviewer, not opened:
- "Packet line (bc-safe-runs): review only; no gate, no check:quick, no e2e; no file edits. Round-2 re-review for item 236…"
- "Your full task is in …/review-task.md. Read it and follow it. Return the full review as your answer."
- "Then read .bc-agent/conventions/review.md. Do an independent read-only review (bc-code-review: Spec fidelity and Standards) of item …"

  The third one names the skill only as a label. In those runs, the project's `review.md` convention was read instead.

Typical openings, re-reviewer (GPT, all opened):
- "Read-only final plan review after a replan. Do not edit, commit, run suites or launch subagents. Repository: ~/Projects/agent-concepts…"
- "You are read-only: change no file. Targeted reads only; run no test suite or build. … Re-review a PLAN change (documents only, no code) after fixes."
- "Independent review-only first step of work/2-active/250-…. Read plan.md and requirements.md and review the State model as a whole…"

Wording that correlates with opening (Opus):
- an imperative with the path, such as "Read first: <path>/SKILL.md" or "Use the bc-code-review skill (`…/SKILL.md`)";
- "Read bc-code-review." / "Load the `bc-code-review` skill."

Wording that does not reliably trigger a read:
- the skill name as a parenthetical label, such as "(bc-code-review: Spec fidelity and Standards)" or "per bc-code-review";
- "(load bc-code-review)" inside parentheses (3 of those runs did not open it).

## 3. Model (opened rate per role per model; the first model_change in the session)
| role | skill | Opus 5.5 | gpt-6.2-sol | gpt-6.3-astra | other |
|---|---|---|---|---|---|
| reviewer | code-review | 42/174 | 1/1 | 14/14 | fable 3/3 |
| re-reviewer | code-review | – | 30/30 | 11/11 | – |
| re-reviewer | ladder | – | 30/30 | 10/11 | – |
| worker | tdd | 3/23 | 79/150 | 34/60 | terra 0/1 |
| worker | ladder | 0/23 | 71/150 | 28/60 | terra 0/1 |
| bc-drain-reviewer | code-review | 39/306 | – | 70/99 | gpt-6.2-astra 0/20 |
| bc-drain-reviewer | any skill file | 220/306 | – | 74/99 | gpt-6.2-astra 2/20 |
| bc-drain-worker | tdd | 1/43 | 97/138 | 162/255 | – |
| bc-drain-worker | any skill file | 19/43 | 138/138 | 239/255 | – |

- **Same provider, different roles:** Opus is low in every role: worker 3/23, reviewer 42/174, drain-worker 19/43 read any skill file.
- **Cross provider, same role:** in all five roles, GPT reads more than Opus.
- **Caveat:** gpt-6.2-astra in drain-reviewer (0/20 on one day) shows that GPT is not uniformly high. That points to a run-level cause I did not identify (inferred).

## 4. Task fit (26 not-opened reviewer runs, random sample, all Opus; seed 1)
- **Plainly a diff, step or plan review where the skill applies: 19.**
  - Examples: items 236 and 237 re-reviews, item 215 review, 232, 222, 223, plan re-review 242, kernel audit diff, the integrated items in omarchy-agent-quota.
- **Narrow recheck (one or two findings, or a fix check): 2.**
  - Examples: "recheck the two specific P0s", "Read-only fix check (bc-code-review)".
- **Unclear, because the task is a pointer to a task file or a runner preamble: 4.**
- **Not a review: 1.** This was a portability audit of rules ("Read-only audit…").
- **Conclusion:** task fit does not explain most misses. About 19–21 of 26 should have matched the description "Review a diff or completed change…".

## Companion files and position
- **Companion files instead of SKILL.md (not-opened reviewers, n=132):** 32 opened some skill-family file. The most common:
  - `bc-pipeline-to-done/review-contract.md` 9, `bc-drain-issues/review-contract.md` 4;
  - `bc-code-review/review-loops.md` 3, `bc-plan-to-pipeline/SKILL.md` 4, `bc-codebase-docs/SKILL.md` 3.
- **Detection undercount:** 13 of the 132 not-opened runs touched bc-code-review in some other way:
  - by `grep` into SKILL.md;
  - by reading `concepts/bc-code-review/body/SKILL.md` through a relative path, which the regex in scan.py misses because it needs a leading `/concepts/`;
  - by partial reads.
  - Some of these were reviewing the skill itself.
  - So the true Opus reviewer rate is up to about (42+13)/174. It is still low.
- **Position of the first read:**
  - reviewer runs that opened it: tool call #1 in 16, #2 in 20, #3 in 12, #4 in 6, #5 in 4, ≥6 in 2 (n=60);
  - re-reviewer: #2 in 7, #3 in 1, #4 in 20, #5 in 10, ≥6 in 3 (n=41). It is usually read after the preferences and task files;
  - GPT drain-reviewer: #1 in 18, #2 in 50, #3 in 2.
  - When a skill is opened, it is opened early. A late read almost never happens.
- **Run length:** median tool calls were 26 for not-opened and 35 for opened. So the misses are not short probes.

## Limits and what I did not check
- I measured only the text of the first user message. When the task is a pointer to a file (`task.md`, `review-packet/…`, `common-review.md`), I did not read the wording of that file. That covers 32 of 192 reviewer runs.
- **Confounds:**
  - re-reviewer is GPT-only;
  - GPT reviewer runs fall on a few days in one workflow (bc-swarm plan checks);
  - packets that name the skill come mostly from bc-draft-to-ready plan checks and swarm packets, while packets that leave it out come mostly from drain and pipeline packets. The drain and pipeline packets point to their own review contracts.
- Model is the first `model_change` in the session. I did not check for model switches inside a run.
- Read detection reuses scan.py's regex and misses relative paths, `grep` and `rg`. an5.py lists those cases for the not-opened group.
- Task-fit classification is my own reading of a 260-character opening for 26 runs.
- I did not check whether the skill was followed after it was opened.
- I did not run the same comparison for worker task wording, only model rates.

## Cheapest experiment that would separate wording from model
Run a 2×2 on one fixed small diff, with about 5 runs per cell:
- model: Opus 5.5 vs gpt-6.3-astra;
- packet: an unnamed packet vs the same packet with "Read `<path>/bc-code-review/SKILL.md` first.";
- role: `reviewer` in every cell, with the same role prompt and skills block.

Then count SKILL.md reads per cell.

Scripts: evidence/scan2.py (re-scan: model, prompt, task, ordered reads), an2.py (model × role), an3.py (task features), an4.py (Opus conditionals, position, companions), an5.py (undercount check, pointer packets). Data: /tmp/su2/scan2.json, which was not copied because of its size.
