# bc-plan-to-pipeline: grill by default when the owner is present, and a survey mode

Why: The owner opens almost every planning session with the same prompt: "grill me… read the ideas in the project and pick what is best to plan… planning only… edit drafts and ready items so the plan is cohesive… consider a map." Two gaps cause this. First, since 2026-12-14 (`f976bdc5`, "Evidence before questions") the skill interviews only on request, so the owner has to ask for the grill every time, even though it used to run by default. Second, the skill needs a named source: it has no mode that surveys the backlog and picks what to plan.
Done when: the four owner decisions below are in `concepts/bc-plan-to-pipeline/body/` with their reasons, `CONCEPT.md` records them, and paired pressure runs (blind vs with skill, pressure-test model) hold for each new rule branch, including an away fixture.
Stage: next
Blocked by: nothing
Kind: concept
Source: bc-plan-to-pipeline (owner grill 2026-12-16)
Dependencies: none new

## Decisions (owner's answers, 2026-12-16)

1. **Grill by default when the owner is present.** When the owner invokes the skill and is present, step 1 runs `bc-grilling` by default. It still answers from the code first, so the owner is only asked real choices. When a drain hands the skill work, when replanning, or when the owner is away, it stays evidence-only, as it is today. This keeps the 2026-12-14 fix (no stalls on unattended runs) and brings back the chain the owner expects.
2. **Survey mode: pick and go.** When no source is named, the skill reads the ideas file, work-drafts and work-ready (never work-shelved), picks a coherent set, and states each pick and each skip with a one-line reason. Correcting the picks is the grill's first question. There is no separate approval stop.
3. **It may edit drafts and ready items to make the plan cohesive.** It may edit, merge, split, re-scope and reorder them. A merged item goes to work-dropped with a pointer to the item that absorbed it. A changed ready item goes back to work-drafts until it passes the ready bar again. Active items are never touched. The close-out lists every edit.
4. **Map: always decided out loud.** Survey mode's reply always includes a line that says "Map: yes/no, because…". It charts a map when the picks still have questions this session's grill cannot settle (research, a prototype, an owner choice to sleep on), or when the picks depend on each other in a way that needs ordering across several sessions. Otherwise there is no map. When the owner is away, the existing rule still applies: if the only open question belongs to the owner, park the item and file the question instead of charting a map.

## Notes for planning

- Read `RELATIONSHIPS.md` first. Decision 1 changes the contract with `bc-grilling`, `bc-pipeline-to-done` (drain handoffs and replanning) and `absent-owner.md`.
- Who else runs this: a stranger's project that has no ideas file (survey mode reads drafts and ready only, or asks), and a tracker-only project (survey mode reads `ready-for-agent` and open issues). Plan both.
- Rewrite the description per the 2026-12-16 proposal (owner-approved wording below), and update `argument-hint` to match. Add the survey sentence and the planning-session trigger phrases ("let's plan", "read the ideas and pick what to plan", "planning only", "make the drafts cohesive"), and drop "interview only on request". Keep "grill me" out of the trigger phrases so `bc-grilling` keeps that trigger. Pressure-check that "grill me about X" still routes to `bc-grilling`, and that a planning-session message with "grill me" in it starts this skill, which then grills by default.
  > One-command planning pipeline — grill the owner when present (evidence-only when handed off or the owner is away), capture the domain model, draft a PRD, and slice it into the project's work pipeline as a work item, into ready-for-agent GitHub issues, or both; when a question this session cannot settle remains, into a map of decision steps worked over later sessions. With no named source, surveys the ideas, drafts and ready items, picks what to plan, and edits them into one cohesive plan. Run to go from an idea, an approved design or the backlog to agent-ready work without remembering the sequence. Use when the user asks to route work into the bc planning loop, or opens a planning session: "let's plan", "read the ideas and pick what to plan", "planning only", "make the drafts cohesive". Planning never builds.
- After it lands, the owner's standard prompt should shrink to just invoking the skill. Check this in a replay of that prompt.
