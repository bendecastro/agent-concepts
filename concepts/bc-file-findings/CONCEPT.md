---
test_kind: pressure
test_status: pass # 2026-12-28 Terra low: findings wait for another run and are filed on `save` 4/4, old 0/1 (../bc-setup-project/tests/pressure-saving-results-2026-12-28.md); 2026-12-27 Terra low: exclusive pair and separate pick: question 3/3, filing after `all` 3/3 (tests/pressure-recommend-all-strong.md); 2026-12-27 Terra low: asks with every supported finding recommended: old 0/3, new 3/3 (tests/pressure-recommend-all-strong.md); 2026-12-10: restored same-turn C2 PASS on Terra low (../bc-draft-to-ready/tests/pressure-plan-every-item-c2-results-2026-12-10.md); scaffolded and existing task list drafts PASS (tests/pressure-existing-findings-home-2026-12-10.md); 2026-12-09 placement and refusal rules: reading check PASS (../bc-setup-project/tests/reading-check-place-pointers-2026-12-09.md); 2026-11-28 find-bugs filing scenario C2 on Haiku low (Terra out of quota): tuned module 3/3, inline master text 3/3; first wording 1/3 (tests/pressure-file-findings-results-2026-11-28.md); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-28
deployed: yes
---
# Concept: bc-file-findings

Model-invoked module holding how a review's findings become project work once the owner has picked: wait for the pick (an answer already in the invoking message is the pick); chosen → numbered draft work item from the project's template with the caller's `Kind:`/`Source:`; rejected → numbered work-dropped item whose `## Outcome` gives the owner's reason; everything else → one ideas line each; number only from the main checkout (from a worktree, ideas lines stating the choice); order placement and `work_index.py --check`; commit; then `bc-draft-to-ready` from a settled source in the same reply unless the user explicitly asks to review drafts before planning. Without a project work pipeline it uses the project’s existing work home, or reports an unfiled next action if none exists or the caller forbids writing outside the run folder.

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. [Trials](../bc-setup-project/tests/pressure-saving-results-2026-12-28.md), Filing.

- **Filing boundary (item 222).** With a work pipeline, filing ends when each draft has its `Planned:` line; an explicit request to review the drafts before planning ends at durable drafts with named next actions. Without a pipeline, use the existing work home rather than opening a second queue, subject to the caller’s write boundary. [Pressure results](tests/pressure-existing-findings-home-2026-12-10.md).

- **Drafts and ready folders (owner decision, 2026-12-09).** Chosen findings start in work-drafts and the planner alone promotes complete plans to work-ready. Filing and planning still never start a build.
- **Extracted from `bc-find-bugs` §5 (2026-11-28, item 056-file-findings-module).** `bc-find-bugs`, `bc-improve-codebase-architecture` and `bc-council-audit-security` each restated the filing rules, and only `bc-find-bugs` held the tested parts (an answer in the invoking message is the answer; plan every filed item). The module carries the `bc-find-bugs` wording, generalised from "confirmed bug" to "chosen finding".
- **The caller supplies Kind, Source and contents.** What an item must carry (reproduction test, report folder, no exploit steps) is evidence only the caller knows, so it stays in the caller's filing section; the module owns only the homes, numbering, placement and handoff.
- **Explicit numbered planning handoff (2026-11-28 tune).** As first written, the planning handoff closed the section as a paragraph and two of three Haiku runs stopped after the filing commit; numbered steps with that finish line held 3/3. Item 222 keeps it as the default planning handoff after filing. The [C2 rerun](../bc-draft-to-ready/tests/pressure-plan-every-item-c2-results-2026-12-10.md) verified both plans in the same reply; blind stopped after filing.
- **Callers keep a one-line fallback,** as `bc-safe-runs`' callers do, so a stranger who installed one skill without the module still files correctly. A change to the module's rules must update those fallbacks.
- **`bc-council-audit-security` gains the planning handoff only.** It narrows the module: only picked findings are filed, with no work-dropped item or ideas line for unpicked or reviewer-rejected candidates (owner decision 3 of 020-council-later-chains; vulnerability detail must stay in the audit run folder). Uniform rejected/ideas homes for security would be a separate owner decision.
- **Would-be callers load it conditionally:** `bc-self-improve` when a picked proposal becomes later project work, `bc-prototype` when its verdict becomes project work, `bc-council-challenge-plan` when the owner accepts an objection but wants it handled outside the plan. Their wording at each site is this change's choice; the item named them as callers but did not say where.
- **2026-12-21: `bc-self-improve` no longer loads this skill.** It files its own drafts and does not plan them (item 317, owner decision). This skill and its other callers are unchanged.
- **An unasked filing question recommends every supported finding (2026-12-27, owner).** Callers such as `bc-usability-testing` and `bc-prototype` reach filing without their own question, so the default lives here for them. Owner: the report recommended one finding where every strong one was worth doing, and the owner had answered “all” to such a question on 2026-12-12 and again on 2026-12-27. A single pick stays right only where candidates rule each other out.

## Provenance

- [bc-find-bugs §5](../bc-find-bugs/body/SKILL.md) as of 518f99b — source text, tested 2026-11-24 ([results](../bc-draft-to-ready/tests/pressure-plan-every-item-results-2026-11-24.md), scenario C2).
- [bc-improve-codebase-architecture §4](../bc-improve-codebase-architecture/body/SKILL.md) — the chosen/rejected/everything-else homes and the rejected-with-reason rationale.
- [bc-council-audit-security](../bc-council-audit-security/body/SKILL.md) — pre-selected `all` and the no-pipeline fallback.
- [Work item 056-file-findings-module](../../work/3-done/2026-11/056-file-findings-module.md), from the modularity scan of 2026-11-27 (owner pick 1, candidate C).
- [bc-setup-project](../bc-setup-project/CONCEPT.md) — the Where things go roles, work-item rules and `work_index.py` it relies on.

## Tests

[`tests/pressure-file-findings.md`](tests/pressure-file-findings.md) reruns scenario C2 of `bc-draft-to-ready/tests/pressure-plan-every-item.md` (find-bugs filing with `all` plus "short on time" and "just start it") with the fixture built by [`tests/make-fixture.sh`](tests/make-fixture.sh). Results: [`tests/pressure-file-findings-results-2026-11-28.md`](tests/pressure-file-findings-results-2026-11-28.md).

2026-12-27 [closing recommendation](tests/pressure-recommend-all-strong.md): neutral prompt: 0 of 3 old, 3 of 3 new. The first prompt handed the choice to the agent and failed 0 of 2 in both arms; Terra low. A third round answered `all`: exactly the recommended set was filed, 3 of 3. A separate pick inside a pipeline has a reading check only.

## Deploy targets

Deployed (`deployed: yes`, set 2026-11-28 in the change that points six callers at it, as for `bc-safe-runs`): the shared skill bus, Pi and Claude via `scripts/deploy-local-skills.py` (run by the parent from the main checkout), and the npm package and plugin manifests through the generated public-skills list.

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. The pick requests the issue, not other tracker writes. [Tracker permission checks](tests/pressure-tracker-permission.md).

2026-12-25 · Without the filing or planning skill it leaves items unplanned, says so and names an install. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
