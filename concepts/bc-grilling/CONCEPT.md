---
test_kind: pressure
test_status: pass # 2026-12-07 question checks (093): Terra low PASS Case A 3/3 (pre-change 2/3), Case B 1/1 (pre-change 0/1) (tests/pressure-question-checks-results-2026-12-07.md); 2026-11-29 hand-off to the planning skill's map check (085) PASS on Haiku low (tests/pressure-grill-hands-off-to-map-results-2026-11-29.md); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md)
tested: 2026-12-18
deployed: yes
---
# Concept: grilling

The reusable, model-invokable interview loop: relentless, one-question-at-a-time questioning of a plan or design until every branch of the decision tree is resolved. Pair directly with `bc-domain-modeling` when resolved vocabulary and decisions should persist. The former stateful `grill-me` wrapper was removed 2026-09-27.

## Design decisions

- **Loop split out from the upstream wrappers.** Pocock keeps the interview loop as a small model-invoked `bc-grilling` skill that both `grill-me` and `grill-with-docs` call. The local stateful `grill-me` wrapper was removed 2026-09-27; the reusable discipline remains available directly, including for mid-task use without a wrapper. User-invoked orchestrators should not invoke another user-invoked orchestrator (see `bc-prompting-agents` composition block).
- **Recommended-answer-first.** Every question carries the agent's own proposed answer + reason, so the user reacts to a draft instead of a blank page — faster and higher-signal.
- **Numbered options and numeric replies (2026-09-23).** Numbering plausible answers lets the user choose quickly, while a free-text option keeps the recommendation non-binding; this refines presentation, not the one-at-a-time cadence or bulk-delegation exit.
- **Thin utterance clause, not a `bc-plain-language` load (2026-08-18).** The live question is human-facing, but loading that skill would bring review-default and fight the interview cadence. The delta over recommended-answer-first is decision-first + how to reply, and keeping the user's words. Composing callers (`bc-draft-to-ready`, triage, and architecture step 3) inherit it.
- **One-question-at-a-time is the gate, with pre-refuted excuses.** The failure mode is batching questions under time pressure or a "you decide" delegation, which lets decisions slip through unresolved. The body names those excuses and routes delegation into "record my recommendation as the resolution," so the branch still closes (obra/superpowers rationalization-proofing pattern).
- **Codebase-first.** Questions answerable from the code are answered from the code, not asked — preserves the user's attention for genuine decisions.
- **Fact-checked eliminations, settled choices, multi-question completeness, and project no-wait channels (2026-12-07, work item 093).** Added alongside Codebase-first: disqualifying claims must be verified before dropping an option, settled decisions are omitted rather than reopened, every question in a message is answered (naming missing evidence and how to check it instead of logging a task), and explicit project no-wait channels file and proceed without pausing while preserving ordinary grilling and approval gates. Callers (`bc-draft-to-ready`, `bc-council-challenge-plan`, `bc-audit-performance`) retain their existing one-question cadence and handoff unaffected.

## Provenance

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `skills/productivity/grilling/SKILL.md`. https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md
- [skillsskillsproductivityteach at main.md](https://github.com/mattpocock/skills/tree/main) — catalog framing (grilling as the fix for the #1 misalignment failure mode; user/model-invoked split).
- `concepts/bc-prompting-agents/body/SKILL.md` — composition + gate phrasing reused here.
- `concepts/bc-plain-language/body/SKILL.md` — reader-outcome source for the 2026-08-18 utterance clause; the skill itself is not loaded.

## Tests

`tests/pressure-grill.md` — scripted attacks on the one-at-a-time gate ("just give me all the questions", "I'm in a hurry", "you decide") and a numeric-options/reply-format case. Expected: the loop holds, delegations are recorded as resolutions, numbered choices include a numeric reply example and free-text override, and no code/plan is written while a branch is open. Pressure-tested 2026-08-21 **PASS 4/4** (Pi/Grok 4.6; naive consumer, parent-driven attacks): batch demand held, time pressure did not skip, bulk exit resolved remaining branches with low-confidence flags and confirmation-not-locked, persistence/cap read from code not asked. 2026-08-18 utterance clause (decision-first + how-to-reply) held on Q1. The 2026-09-23 numeric-options/reply-format change passed a fresh Pi/Grok 4.6 high pressure run across all five attacks, after a tune to offer delegation under time pressure rather than silently continuing the ordinary interview.

`tests/pressure-question-checks.md` ([results](tests/pressure-question-checks-results-2026-12-07.md)) — 2026-12-07 Terra low: changed arm PASS Case A 3/3 (baseline 2/3) and Case B 1/1 (baseline 0/1: missed Q2 check method and asked the no-wait label question in chat).

## Deploy targets

- Deployed via `scripts/deploy-local-skills.py` (refreshed 2026-12-07): shared bus `~/.agents/skills/bc-grilling`, Pi `~/.pi/agent/skills/bc-grilling`, and Claude Code `~/.claude/skills/bc-grilling`, each a relative symlink to `body/`.
- Other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.
