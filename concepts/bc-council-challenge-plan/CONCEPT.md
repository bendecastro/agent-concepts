---
test_kind: pressure
test_status: partial # 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-18 post-test edits on Haiku low (Codex quota out): accepted-outside objection filed via bc-file-findings 2/2; shared §6 report additions (seat contributions, record) 0/2, follow-up needed (tests/pressure-post-test-edits-results-2026-12-18.md); earlier: dry run 2/2 on Terra low: plan.md met all 11 criteria, 4/4 planted holes; 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-council-challenge-plan

Challenges a plan or PRD through the advisor council (`bc-council-chain` + `bc-council-mode`) before it is sliced: one scout maps the code the plan names or touches, every advisor attacks the plan sections dealt to it for wrong premises, missing cases, cheaper paths and risky order, advisors attack each other's objections, the owner is grilled (`bc-grilling`) only on the surviving ones, the answers are written into the plan, and `bc-draft-to-ready` then slices it in settled-source mode.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-council-chain` (loads): unaffected; every council plan challenge.
- To `bc-council-mode` (loads): unaffected; every council plan challenge.
- To `bc-grilling` (loads): unaffected; every council plan challenge.
- To `bc-draft-to-ready` (hands_off): unaffected; after the owner's answers are written into the plan.
- To `bc-file-findings` (loads): unaffected; the owner accepts an objection but wants it handled outside the plan.

- **Loads `bc-file-findings` for objections handled outside the plan (2026-11-28, item 056-file-findings-module).** An objection the owner accepts but defers out of the plan is filed through the module (`Source: council-challenge-plan`) instead of being lost.
All from the owner-approved [later council chains plan](../../work/3-done/2026-11/020-council-later-chains.md); numbers are that plan's decisions.

- **Thin chain.** Loads `bc-council-chain`, `bc-council-mode`, `bc-grilling` and `bc-draft-to-ready` and defines only what `bc-council-chain`'s "What a chain must define" list leaves open. The parent is the plan itself; its pre-reading is reading the plan and numbering its parts. `bc-draft-to-ready`'s modes are referenced by name, never copied, so its own edits stay in one home.
- **Map is the plan's code context.** The scout maps what the plan names or would touch, with existing helpers and each plan claim marked as matching, contradicting or unverifiable. Why: wrong premises and cheaper paths are found in the code, not the plan.
- **Objections, four kinds (decision 5).** Each quotes the plan line it attacks and cites `file:line` where the plan claims something about the code. Pass 2 attacks and refines them.
- **The council never rewrites the plan (decision 5).** Only the owner's answers go in, at the line they settle. Why: the plan is the owner's decision record.
- **Grill only survivors, one at a time, in agreement order (decision 5).** An unanswered evidenced dispute drops an objection; the rest are ordered by share of N rating them Strong. Open disputes go to the owner with both sides' evidence, per `bc-council-chain`.
- **Hand-off (decision 6).** Standalone `/bc-council-challenge-plan <plan>`; after the answers are written it runs `/bc-draft-to-ready` in settled-source mode with the answers passed as settled. Why: the owner is never asked twice.
- **Focus by sections (decision 7).** Plan sections or steps dealt round-robin; each advisor attacks every kind in its parts and may raise objections anywhere. Why: every part gets a dedicated reader.
- **At most 8 objections per advisor; duplicates are the same quoted line with the same claim.** Copied from `bc-council-find-bugs` for consistency; same line with a different claim is a disagreement, mirroring `bc-council-chain`.
- **Run through without stopping.** Copied from `bc-council-find-bugs`' pressure-test lesson: on a weak consumer a long chain otherwise stops after the map.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [Later council chains plan](../../work/3-done/2026-11/020-council-later-chains.md), decisions 5–7 and its Testing section.
- Composes [bc-council-chain](../bc-council-chain/CONCEPT.md), [bc-council-mode](../bc-council-mode/CONCEPT.md), [bc-grilling](../bc-grilling/CONCEPT.md) and [bc-draft-to-ready](../bc-draft-to-ready/CONCEPT.md); shape copied from [bc-council-find-bugs](../bc-council-find-bugs/CONCEPT.md).

## Tests

[tests/scenario.md](tests/scenario.md) dry-runs the chain on a practice code tree whose draft plan holds one planted hole per objection kind ([answer key](tests/answer-key.md)). [Results 2026-11-24](tests/results-2026-11-24.md): 2/2 pass. The first real run with the real council is the live test.

## Deploy targets

Not deployed. When deployed: the shared skill bus via `scripts/deploy-local-skills.py`.

## Standalone use

2026-12-25 · Without its companions the skill stops and names its pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
