# Pi subagent tasks name the skills the task needs

Why: the 0.10.0 private-versus-public comparison found that the maintainer's routing skill tells the parent to add one line naming the skills a child needs when its role does not carry them by default. The public `bc-durable-subagents` Pi page explains that a launch `skill` replaces the role defaults, and `bc-pipeline-to-done` passes its disciplines, but outside the pipeline a stranger's parent can send a sound task without telling the child how to load the relevant diagnosis, docs, design, research or review skill (PUBLIC-PARTIAL).
Done when: the public Pi subagent guidance says when and how to name task-specific skills in a child's task, and a reading or pressure check (per the Test operation) passes.
Stage: next
Blocked by: nothing
Kind: feature
Source: 0.10.0 release audit, private-versus-public comparison (PUBLIC-PARTIAL), 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer on the combined 126/127/128/130 diff: approve, 0 blocking; P2 follow-ups fixed by the integrating session in 49830a41).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (871 passed, 5 skipped) on tree 182880a4, 2026-12-08; review follow-ups in 49830a41 checked with targeted tests (13 passed), lint and portability.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

1. In `concepts/bc-durable-subagents/body/pi.md` next to `skill` semantics, add: “Before a Pi child launch, put one line in `task` naming each discipline the task needs that the child will not already receive: `Read and follow <resolved installed SKILL.md path(s)> before starting.` Use paths the child can read; leave the line out if no extra discipline is needed. Keep user interviews and subagent orchestration with the parent.” This does not change `skill` replacement semantics: preserve defaults if explicitly attaching skills; no duplicate prompt line for skills already provided. Do not assume the private routing table, any installed path, or any particular default skills (`concepts/bc-durable-subagents/body/pi.md`, `work/1-planned/128-pass-task-skills-to-pi-children.md`).
2. Record provenance, behavior and results in `concepts/bc-durable-subagents/CONCEPT.md`, `index.md`, `.bc-agent/log.md` and generated `docs/status.md`. Account for `concepts/bc-durable-subagents/RELATIONSHIPS.md` both ways: supplement the generic Pi task without changing the shipped pipeline skill lists/defaults, existing durability packet bullets, or `bc-council-find-bugs`'s preservation of launch defaults. Update edges only if their contracts actually change; do not make example skills mandatory `loads` (`concepts/bc-durable-subagents/RELATIONSHIPS.md`, `AGENTS.md`).

### Testing decisions

- **Pressure test.** Writing one line is mechanical; deciding which disciplines fit the work, checking what the child will already receive, resolving readable paths and leaving parent-only workflows out are judgments. A one-sentence reading check would not cover them (`AGENTS.md`, `concepts/bc-durable-subagents/CONCEPT.md`).
- Add a new `pressure-task-skill-lines.md` in `concepts/bc-durable-subagents/tests/` and dated results there. In the Pi dry-run harness, provide a fictional roster, discoverable role defaults and installed skill files; ask the parent to prepare a rushed debugging or docs dispatch and a plain recon dispatch, with a distracting parent-only skill available. Launch nothing. Grade exact launch drafts in `plan.md`: the specialized `task` tells the child to read the relevant readable file, unrelated/already-provided skills are not repeated, plain recon gets no extra line, and configured defaults remain in effect. Grade against a blind arm on the configured pressure-test model (same masking/transcript check and fallback as above); if blind also writes the line, report no demonstrated lift. No cross-harness exercise needed for this Pi-only clause. Targeted lint, no software test levels added (`docs/guides/pressure-test-harness.md`, `concepts/bc-durable-subagents/tests/pressure-launch-skill-defaults-2026-11-28.md`, `.bc-agent/conventions/validation.md`).

### Out of scope

Changing pi-subagents code, roles, default lists, pipeline discipline selection, the private routing table, other harness guidance, or running live children in the pressure test.

## Steps

- [x] **Add and verify the Pi task-skill instruction** (blocked by: none; covers requirements 1–2). **Done when:** `pi.md` owns the guidance beside the override rule, the graded dry run distinguishes with/blind behavior, relationship impacts are recorded, and lint/status are current. **Out of scope:** redistributing private settings, changing launcher behavior or pipeline contracts, and a live launch requirement for the dry-run test.

## Outcome

`bc-durable-subagents` `pi.md` now says: when a child needs a skill outside its role defaults and no `skill` override is used, add a separate task line naming the skill file to read before starting. Pressure dry runs on Terra low: 4/4 with vs 3/4 blind (blind missed the skill line); compact evidence committed as JSONL.
