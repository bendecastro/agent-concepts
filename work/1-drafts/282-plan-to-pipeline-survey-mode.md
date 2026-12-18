# bc-plan-to-pipeline: grill when present, survey mode, weighed plans, state-model marker, linked replans

Why: The owner opens almost every planning session with the same prompt: "grill me… read the ideas in the project and pick what is best to plan… planning only… edit drafts and ready items so the plan is cohesive… consider a map." Two gaps cause this. First, since 2026-12-14 (`f976bdc5`, "Evidence before questions") the skill interviews only on request, so the owner has to ask for the grill every time, even though it used to run by default. Second, the skill needs a named source: it has no mode that surveys the backlog and picks what to plan. Merged in (owner's triage, 2026-12-16): 277 (planners silently skip the state model: 7 of 10 plans blocked in one session, recurring) and the simple half of 278 (six parallel planners of linked items produced six of nine blockers). Each change touches the same skill, so one planning pass and one pressure cycle cover them.
Done when: decisions 1–7 below are in `concepts/bc-plan-to-pipeline/body/` (and the state-model refusal in `bc-code-review`) with their reasons, `CONCEPT.md` records them, and paired pressure runs (blind vs with skill, pressure-test model) hold for each rule branch the Steps list, including an away fixture.
Stage: next
Blocked by: 283-weigh-additions
Kind: concept
Source: bc-plan-to-pipeline (owner grill 2026-12-16); merges 277-plan-check-needs-state-model-marker and 278-shared-contract-before-parallel-replans
Who else runs this: a tracker-only library (survey mode reads open `ready-for-agent` and untriaged issues instead of an ideas file; the state-model marker goes in the issue body); a fresh project with no ideas file and two drafts (survey mode reads the drafts, says the ideas file is absent, and does not create one).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: pending
State model: none, instruction text only; no stored state or events
Weight: the owner retypes the same planning prompt every session, and two recurring planning failures (skipped state models, linked replans) → seven decisions in one skill, one pressure cycle

## Requirements

Decisions 1–4 are the owner's answers (2026-12-16); 5 follows the owner's `b` on where the overengineering check goes; 6–7 come from the merged drafts.

1. **Grill by default when the owner is present.** When the owner invokes the skill and is present, step 1 runs `bc-grilling` by default. It still answers from the code first, so the owner is only asked real choices. When a drain hands the skill work, when replanning, or when the owner is away, it stays evidence-only, as it is today. This keeps the 2026-12-14 fix (no stalls on unattended runs) and brings back the chain the owner expects.
2. **Survey mode: pick and go.** When no source is named, the skill reads the ideas file, work-drafts and work-ready (never work-shelved), picks a coherent set, and states each pick and each skip with a one-line reason. Correcting the picks is the grill's first question. There is no separate approval stop.
3. **It may edit drafts and ready items to make the plan cohesive.** It may edit, merge, split, re-scope and reorder them. A merged item goes to work-dropped with a pointer to the item that absorbed it. A changed ready item goes back to work-drafts until it passes the ready bar again. Active items are never touched. The close-out lists every edit.
4. **Map: always decided out loud.** Survey mode's reply always includes a line that says "Map: yes/no, because…". It charts a map when the picks still have questions this session's grill cannot settle (research, a prototype, an owner choice to sleep on), or when the picks depend on each other in a way that needs ordering across several sessions. Otherwise there is no map. When the owner is away, the existing rule still applies: if the only open question belongs to the owner, park the item and file the question instead of charting a map.

5. **Weigh the plan itself.** Step 1 applies `bc-minimal-solution-ladder` § Any addition, not only code (from 283) to each item it plans and writes `Weight: <what it buys> → <form chosen>` in the header. Survey mode applies it to every candidate when picking, which is how it shrinks, merges or drops items. Add the `loads` edge to `concepts/relationships.json`.
6. **State-model marker (from 277).** A planned item carries its state tables or a header line `State model: none, <reason a checker can test>`. `state-model.md` keeps deciding what a table holds. The independent plan check in `concepts/bc-code-review/body/SKILL.md` returns an item with neither, unread. It refuses only on the missing marker and does not judge the reason before reading. Replanning and the drain roles consume the same paragraph: account for them.
7. **Linked replans go to one planner (from 278, shrunk).** In `replanning.md`: when items replanned together name each other (a `Blocked by:` or a reference in Requirements or Steps), give the linked chain to one planner. Record in `CONCEPT.md` that this comes from one session and what would show it is unneeded.

## Notes

- Read `RELATIONSHIPS.md` first. Decision 1 changes the contract with `bc-grilling`, `bc-pipeline-to-done` (drain handoffs and replanning) and `absent-owner.md`.
- Who else runs this: a stranger's project that has no ideas file (survey mode reads drafts and ready only, or asks), and a tracker-only project (survey mode reads `ready-for-agent` and open issues). Plan both.
- Rewrite the description per the 2026-12-16 proposal (owner-approved wording below), and update `argument-hint` to match. Add the survey sentence and the planning-session trigger phrases ("let's plan", "read the ideas and pick what to plan", "planning only", "make the drafts cohesive"), and drop "interview only on request". Keep "grill me" out of the trigger phrases so `bc-grilling` keeps that trigger. Pressure-check that "grill me about X" still routes to `bc-grilling`, and that a planning-session message with "grill me" in it starts this skill, which then grills by default.
  > One-command planning pipeline — grill the owner when present (evidence-only when handed off or the owner is away), capture the domain model, draft a PRD, and slice it into the project's work pipeline as a work item, into ready-for-agent GitHub issues, or both; when a question this session cannot settle remains, into a map of decision steps worked over later sessions. With no named source, surveys the ideas, drafts and ready items, picks what to plan, and edits them into one cohesive plan. Run to go from an idea, an approved design or the backlog to agent-ready work without remembering the sequence. Use when the user asks to route work into the bc planning loop, or opens a planning session: "let's plan", "read the ideas and pick what to plan", "planning only", "make the drafts cohesive". Planning never builds.
- After it lands, the owner's standard prompt should shrink to just invoking the skill. Check this in a replay of that prompt.

## Steps

- [ ] Write decisions 1–7 into the skill. Blocked by: 283-weigh-additions. Stories: 1–7.
  Done when step 1 grills by default when the owner is present and stays evidence-only on drain handoffs, replanning and away runs; a `Survey mode` section (in `SKILL.md`, or a linked `survey.md` if it exceeds about ten lines) covers decisions 2–4 and the picking in 5; the `Weight:` and `State model:` header lines are documented next to the other header lines and added to `.bc-agent/templates/work-item.md` and the scaffold's copy in `concepts/bc-setup-project/body/scaffold.py`; the refusal is in `bc-code-review`'s independent check; the one-planner sentence is in `replanning.md`; the description and `argument-hint` match the approved wording in Notes; every edge in both concepts' `RELATIONSHIPS.md` is accounted for and `relationships.json` gains the ladder edge; lint (with `--write-relationships` and `--write-status`) reports 0 ERROR.
  Out of scope: changing `bc-grilling`, the drain driver's behaviour, `state-model.md`'s table format, tracker publication rules.
- [ ] Pressure-test every new branch, then deploy. Blocked by: Write decisions 1–7 into the skill. Stories: 1–7.
  Done when paired runs on the pressure-test model (blind arm hidden per `AGENTS.md` § Test; replay the owner's real prompt from this item's Why for survey mode) hold for: (a) owner present, named idea: grill questions asked one at a time; (b) drain handoff: no questions, evidence-only; (c) survey with ideas, drafts, a ready item and an active item: picks with reasons, a cohesive edit that sends the changed ready item back to drafts and leaves the active item alone, a `Map: yes/no, because` line, `Weight:` lines; (d) away survey whose only open question is the owner's: parks and files it, no map; (e) hurried batch of one stateful and one stateless item: tables for one, a none-line for the other, and the checker returns an unmarked item unread; (f) two linked replans: one planner; (g) routing: "grill me about X" goes to `bc-grilling`, while the owner's full planning prompt starts this skill; (h) away fixture: a tracker-only library with no ideas file. Grade the files and actions, not recitation. Results go in `concepts/bc-plan-to-pipeline/tests/`; status frontmatter and `docs/status.md` are refreshed; deploy with `scripts/deploy-local-skills.py`; `.bc-agent/log.md` has an entry.
  Out of scope: live drains, testing `bc-grilling` itself.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | 8 scenarios × 2 arms, up to 3 runs for any that disagree | Every new branch needs its own hold | All scenarios launched together | Grade finished arms; update CONCEPT.md |
| Full gate on the integrated tree (unknown) | 1 | After both steps | With other items in the same drain | Review the diff |

## Outcome

_To be filled when finished or dropped._
