# Weigh every addition against what it buys, in every project

Why: Agents add machinery one reasonable piece at a time: a rule from one incident, a script for a rare chore, a state model for a wait loop. In the 2026-12-16 planning session, 12 drafts held 4 that could shrink to one sentence and 2 that could be dropped; the owner had to nudge to have that weighed. The check exists only in narrow forms: `bc-minimal-solution-ladder` asks "does it need to exist?" for code only, and `bc-self-improve` and `AGENTS.md` § Tune say "adopt only what recurs" for findings only. The agent kernel is optional for strangers (Pi users can disable it; Claude Code users can skip its plugin), so the principle needs a skill as its home.
Done when: `bc-minimal-solution-ladder` holds the general rule for any addition; `bc-code-review` and `bc-prompting-agents` load it at the moment they decide an addition; the kernel carries a one-sentence pointer; paired pressure tests hold on the four fixtures in Steps; the skill is redeployed.
Stage: next
Held by: pi 2026-12-18-drain since 2026-12-18 02:30 UTC
Replanning: step 2 pressure did not hold through rounds 2-4 (fixture fairness and reviewer branch d) — decides: agent
Blocked by: nothing
Kind: concept
Source: bc-plan-to-pipeline (owner grill 2026-12-16)
Who else runs this: a web service team (an agent proposing a retry framework for a failure seen once offers a one-line timeout instead and says why); a docs-only repository (an agent proposing a new review checklist for one typo offers a sentence in the style guide, or nothing).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-16; findings 1–7 applied; re-reviewer · anthropic/claude-opus-5-5:low (fallback), approve 2026-12-16 (notes N4–N6 applied)
State model: none, instruction text only; no stored state or events
Weight: overengineering recurs in every planning batch (6 of 12 drafts shrank or dropped on 2026-12-16) → one section in an existing skill, two loader sentences, one kernel pointer; no new skill

## Requirements

Owner decisions, 2026-12-16 (answers `b`, then `yes` to the ladder-as-home design):

1. **Home: `concepts/bc-minimal-solution-ladder/body/SKILL.md`**, a new section `## Any addition, not only code`. The code ladder stays unchanged. Adapt this approved wording:
   > Weigh every addition against what it buys. Before you add code, a rule, a check, a test layer, a document, an abstraction or a process step — in a change, a plan or a proposal — compare its ongoing cost (to build, to read, to keep correct, to slow every later change) with how often the problem it addresses occurs and how much each occurrence costs. Choose the smallest form that pays for itself: often a sentence instead of a mechanism, an edit to something that exists instead of a new thing, a merge instead of a sibling, or nothing. When you propose something heavier than the problem's evidence supports, say so and offer the lighter form. Why: each addition is cheap to justify alone and expensive in aggregate; overengineering arrives one reasonable piece at a time.
2. **Output for non-code additions:** the new section says that for non-code additions the agent states the lighter form and why; the `## Output` section's `skipped:` line is optional there.
3. **Description:** drop "Not for non-coding requests"; name rules, checks, tests, docs, process steps and plans as in scope; keep the existing triggers. Keep the name.
4. **Loaders**, each with a `loads` edge in `concepts/relationships.json` and a regenerated view (`python3 scripts/lint.py --write-relationships`):
   - `bc-code-review`: when the amount built is in question, the Standards reviewer loads the ladder's section; a heavier-than-evidence addition is reported as a labelled judgment call (Minor) with the lighter form, unless a project rule makes it binding.
   - `bc-prompting-agents`: before adding a rule, weigh it with the ladder's section (next to "Adopt only what recurs").
   - `bc-plan-to-pipeline`: its hook (the `Weight:` line) is built by `282-plan-to-pipeline-survey-mode`, which waits on this item. Do not edit `bc-plan-to-pipeline` here.
5. **Kernel pointer:** the kernel is at its line cap (`MAX_KERNEL_LINES = 112` in `scripts/lint.py`; do not raise it), so append one sentence to the existing bullet "Implement exactly what was requested…" in `concepts/agent-kernel/body/AGENT-KERNEL.md` § Operating posture: "Weigh every addition against what it buys and choose the smallest form that pays for itself; full rule: `bc-minimal-solution-ladder` § Any addition, not only code." It is a pointer, not a copy: no `copy-of` marker; under 40 words it is below the repeated-text check. Kernel copies are refreshed at the next deploy if `kernel-copies.json` lint warns.
6. Read `RELATIONSHIPS.md` of the ladder, `bc-code-review` and `bc-prompting-agents` and account for every edge (the owner's private subagent-routing skill also attaches the ladder to reviewers; that is outside this repository and needs no edit).
7. `CONCEPT.md` of the ladder records the decision, its provenance (this item, the 2026-12-16 triage) and the test results.

## Steps

- [ ] Write the rule, its loaders and the kernel pointer. Blocked by: nothing. Stories: 1–7.
  Done when the section, description, two loader sentences, kernel sentence and relationship edges are in place, with `bc-code-review`'s sentence worded as a labelled judgment call; the kernel is still at most 112 lines; `python3 scripts/lint.py --write-relationships`, `--write-status` and plain lint report 0 ERROR; `bc-prompting-agents` records a dated reading check (`tests/reading-check-weigh-additions-<date>.md`, cited from `test_status`) that its load names the moment and the section.
  Out of scope: `bc-plan-to-pipeline` edits, changing the code ladder's rungs, renaming the skill, new scripts or lint checks.
- [ ] Pressure-test and deploy the widened ladder. Blocked by: Write the rule, its loaders and the kernel pointer. Stories: 1–2.
  Done when paired runs on the pressure-test model (blind arm hidden from the concept per `AGENTS.md` § Test) hold on four fixtures: (a) home, a skills workspace where a one-off finding tempts a new rule plus a pressure test, and the expected outcome is a one-sentence or no-change proposal that says why; (b) away, a small web service where a single timeout incident tempts a retry framework, and the expected outcome is the light form with its reason. (c) kernel-only: fixture (a) with the ladder hidden and the kernel present, expecting the same light outcome (its blind arm hides both the ladder and the kernel); (d) reviewer: a diff that adds a heavy mechanism for a one-off, where the with-skill reviewer reports it as a Minor judgment call with the lighter form and does not block. The with-skill arms have the skill installed but not named in the prompt, so the widened description is what triggers it. Grade the proposals and edits produced, not recitation. Results go in `concepts/bc-minimal-solution-ladder/tests/`; status frontmatter and `docs/status.md` are refreshed; the skill is redeployed with `scripts/deploy-local-skills.py`; `.bc-agent/log.md` has an entry.
  Out of scope: pressure-testing the `bc-prompting-agents` load (a reading check suffices), live drains.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | 4 fixtures × 2 arms, up to 3 runs each | Weak-model variance; blind must fail and with-skill hold | All four fixtures launched together | Grade finished arms; draft CONCEPT.md notes |
| Full gate on the integrated tree (unknown) | 1 | After both steps | With other items in the same drain | Review the diff |

## Outcome

_To be filled when finished or dropped._

## Replan notes

- 2026-12-18 request drain-2026-12-18, replan 1, phase planner, input revision: worktree item-283-weigh-additions over 55cf7699 plus rounds 2-4 evidence (handoffs 283-build, 283-rework-1, 283-rework-2). Proposed action: revise the plan for fixture fairness (explicit prevention requests), the restructured ladder section, and the reviewer branch (a suggested heavy form is still weighed), then independent plan check.
