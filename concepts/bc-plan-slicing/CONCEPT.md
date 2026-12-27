---
test_kind: pressure
test_status: partial # 2026-12-27 install ordering retest: home 2/2, away 0/2 (both gate before release; one check item deploys, one plan delays closeout until after deployment) (tests/pressure-install-step-order.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-22 item 322: incoming job packet review; 2026-12-16 Terra low: direct print assessment 1 of 1 run vs blind 0 of 1 (tests/pressure-shelf-split.md); 2026-12-10 Terra low passed both prefactor treatments (../bc-ready-to-done/tests/pressure-parallel-build-and-slicing-results-2026-12-10.md); 2026-12-10 planning run facts: Terra low retry passed real ordering, execution Notes, and no drain-run count, and a fresh slow-replay fixture passed Notes placement (blind missed) (../bc-draft-to-ready/tests/pressure-planner-records-run-facts-results-2026-12-10.md); 2026-12-10 Schedule dry runs: Terra low 4/4 overall vs blind 0/4 (bc-safe-runs/tests/pressure-schedule-results-2026-12-10.md); no-approval-stop change passed 2026-11-24 (Terra low); wide-refactor and unsafe-split checks not exercised; 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-27
deployed: yes
---
# Concept: bc-plan-slicing

Model-invoked discipline that breaks a plan/spec/PRD into independently-grabbable **vertical tracer-bullet slices**, dependency-ordered, and finalized by the agent without stopping for human approval. Holds the reusable *slicing* behavior; it does NOT publish and does NOT touch any parent issue. The user-invoked `bc-to-tickets` wraps it with GitHub publication, and `bc-draft-to-ready` publishes its output as part of the planning run.

## Design decisions

- 2026-12-27 (planning incident): Put install ordering in the slice rules: the planner chooses the item boundary while it can still separate proof of deployment from a gate that must precede release.

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions. Other edges accounted for below.

- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.
- From `bc-to-tickets` (loads): new for slicing the specification into tickets.

2026-12-22 · Item 322: Deliver disciplines by job; the code review contract stands alone.

- From `bc-draft-to-ready` (loads): unchanged: unconditional scope.
- To `bc-safe-runs` (loads): unchanged: returning the final slice breakdown.
- To `bc-domain-modeling` (depends_on_contract): unchanged: glossary discovery in legacy projects.
- From `bc-ready-to-done` (loads): explicit packet delivery: a planner packet.

- **Drafts blocked by shelved work (280-shelve-drafts).** A split assessment returns a partition, not a ticket breakdown. The planner still needs to resolve scope and review the new plan.

- **Slice only meaningful enabling work separately (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a fixed prefactor-first split. A shared or independently verifiable prefactor merits the extra handoff; one that only enables one slice belongs with that slice. The planning pipeline still consumes the same slice and Schedule formats. [Pressure results](../bc-ready-to-done/tests/pressure-parallel-build-and-slicing-results-2026-12-10.md).

- **Slicing returns execution facts, not drain runs (owner decision, 2026-12-10, item 231).** Call out an item that changes its own gate, shared-file overlap, and slow steps in Notes; only true ordering goes in `Blocked by:`. The driver decides drain-run count. Safe Runs still owns the Schedule of operations. [Pressure results](../bc-draft-to-ready/tests/pressure-planner-records-run-facts-results-2026-12-10.md).

- **Schedule belongs to the breakdown (2026-12-10, item 214).** [Safe Runs](../bc-safe-runs/CONCEPT.md) defines the Schedule once; the caller receives it separately from individual slices, so issue bodies and the approval contract are unchanged. [Schedule pressure tests](../bc-safe-runs/tests/pressure-schedule.md).

- **Renamed from `issue-slicing` (2026-11-24, owner decision).** It slices into work items as well as tracker tickets, the same reason `bc-plan-to-issues` became `bc-draft-to-ready`. The old name stays as a deploy alias (`DEPLOY_ALIASES`).
- **Extracted from the then-named `to-issues` (refactor 2026-06-20; renamed `bc-to-tickets` 2026-07-11).** Same motivation as `bc-prd-drafting`: split reusable slicing behavior out of the user-invoked publication orchestrator so `bc-draft-to-ready` can inline a model-invoked discipline instead of calling another user-invoked orchestrator (composition boundary; see `bc-prompting-agents`).
- **The ticket template lives here, not in the orchestrator** — one home, no drift between `bc-to-tickets` and `bc-draft-to-ready`.
- **Vertical slices, not horizontal.** Each slice cuts end-to-end through every layer and is independently demoable — the tracer bullet. Horizontal slices are the named anti-pattern, shared with `bc-tdd`.
- **Prefactor first.** "Make the change easy, then make the easy change" — prefactoring is its own first slice.
- **Wide refactors expand–contract.** A mechanical change whose blast radius prevents independently green vertical slices expands the new form beside the old, migrates callers in bounded green batches, then contracts only after every batch lands.
- **Fresh-context sizing.** Ordinary slices fit one fresh agent context; split before a handoff becomes necessary.
- **Drain-lifecycle sizing is qualitative, not a token-threshold readiness gate.** Audit + build + independent review + likely rework—not implementation alone—inform whether a slice fits the executor's lifecycle. When scope, compatibility surface, external semantics, migration risk, or likely rework make end-to-end verification and safe rework implausible, split at independently verifiable behavior boundaries; if the user rejects a necessary split, do not label the unsplit work agent-ready. Explain the judgment in the reported breakdown. Do not invent token estimates or treat former 200k/300k executor limits as current requirements; when one slice cannot be verified and reworked safely, the agent splits it rather than handing it back as agent-ready.
- **No approval stop (owner decision 2026-11-24).** The agent checks granularity and dependencies itself, finalizes, and shows the final breakdown as a report rather than a question. Replaces the former quiz-before-finalize gate, which explicitly refused "I trust you" as approval: the owner now trusts model slicing and the stop blocked the pipeline from running on its own. A user who asks in the request to review the slices first still gets a draft and a wait. In `bc-draft-to-ready` the grill is now the only human gate before the AFK executor.
- **Hands back, never publishes.** Returns final slices in dependency order for the caller to publish with real `#NN` references; never creates/closes/modifies a parent ticket.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- 2026-12-20, item 309 (editor prerequisite incident). Pass exact external prerequisites or unresolved evidence to the planner, not to the local step graph.

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — original `to-issues` body and template; this discipline is the slicing half of that skill, split out.
- Matt Pocock upstream `skills/engineering/to-tickets/SKILL.md` at `391a2701dd948f94f56a39f753f8eea9a859c87` — fresh-context sizing and wide-refactor expand–contract exception. https://github.com/mattpocock/skills/blob/391a2701dd948f94f56a39f753f8eea9a859c87/skills/engineering/to-tickets/SKILL.md
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's `/prd-to-issues` step and the tracer-bullet framing.
- `concepts/bc-prompting-agents/body/SKILL.md` — composition boundary that motivates the split.
- `concepts/bc-ready-to-done/body/SKILL.md` — executor lifecycle, review/rework bounds, and recovery contract; its former 200k/300k token gates were removed from current policy on 2026-09-26.

## Tests

- [Install step ordering](tests/pressure-install-step-order.md), 2026-12-27.
- [Qualified waits, 2026-12-20](../bc-setup-project/tests/pressure-qualified-waits.md): Terra low paired dry runs; planning placeholder corrected on retry. First real use is the live test.

`tests/scenario.md` — verifies vertical (not horizontal) slicing, fresh-context and qualitative drain-lifecycle sizing, the expand–contract exception, finalizing without an approval stop (draft-and-wait only on explicit request), the no-publish / no-touch-parent boundary, and dependency-ordered handback. The 2026-08-17 direct pressure pass exercised the former token-threshold policy; current qualitative-sizing expectations were updated 2026-09-26 and were partly exercised on 2026-11-24, when the removal of the approval quiz passed on Terra low (finalizes without asking; still waits when asked to review first; baseline sliced horizontally). Prior pressure also ran transitively via `bc-to-tickets` (then named `to-issues`) and `bc-draft-to-ready`.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-plan-slicing` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Standalone use

2026-12-25 · The prototype-snippet exception is written out instead of pointing at `bc-prd-drafting`, which is outside the pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
