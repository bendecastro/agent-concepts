---
test_kind: pressure
test_status: pass
# 2026-12-28: installed line run for real on Pi, four cases, one run each, stand-in council (tests/installed-line-results-2026-12-28.md); ten pressure cases (tests/pressure-installed-line-2026-12-28.md).
# 2026-12-28: pinned Build: stop, return and rank change, one to seven runs per cell (../bc-ready-to-done/tests/pressure-ordered-delivery.md).
# 2026-12-28: Build before its Plan saved the repair without a pin, one run (../bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md).
# 2026-12-28: Pi and Codex recorder cells, missing-tool check; live council to its owner question (tests/pressure-command-authority.md).
# 2026-12-28: assignment recovery and entry controls, one run per cell or stated repeat (tests/pressure-continuation-2026-12-28.md).
# 2026-12-28: saved progress outstanding, 1 of 1 dry run held per scenario with the skills, 0 of 1 blind (../bc-ready-to-done/tests/pressure-checkout-status.md).
# 2026-12-27: authorized break and refusal on its copy held in 1 of 1 run (../bc-setup-project/tests/pressure-sequence-coordination.md).
tested: 2026-12-28
deployed: yes
---
# Concept: bc-continue-work-sequence

A leftover checkpoint lock identifies the process, never permission to remove it. [Managed progress trials](../bc-ready-to-done/tests/pressure-checkout-recovery.md) did not establish exact checkout equivalence. The [managed helper tests](tests/test_managed_progress.py) exercise a separate durable progress receipt, raw line checks and gates on clean copies. A checkpoint cannot change checkout status or HEAD.

Explicit continuation of indexed project tasks, named batches, investigations and accepted actions through a session break. The [checkpoint helper](body/checkpoint.py) derives one progress change from the installed reader and revalidates the proposed bytes with it. Run evidence and authorization belong to the caller: neither a local lock nor v1 data authenticates them. No scheduler, work launcher or extra lease.

## Provenance

Approved state model for `384-one-machine-runs-the-line`, [decision 0008](../../docs/decisions/0008-sequence-authority.md): the committed marker travels with a clone; checkout registration does not. The installed policy and index govern line saves, not a project-supplied reader.

The entry model in `383-agents-ask-about-the-line` separates [discovery](../bc-handoff/body/work-entry.md) from an explicit continuation. The run model in `385-agents-run-the-line` sends an explicit run answer straight to continuity checks; order alone never invokes the helper. The caller must match the checkout run: permission to checkpoint is not permission to act.

Owner Sequence interview and approved recovery model, 2026-12-20, item 306. Uses the [Sequence v1 contract](../bc-setup-project/body/work-data.md) and adapts the loading-versus-authorization and untrusted-input guidance from [Prompting Agents](../bc-prompting-agents/body/SKILL.md).

Planning uses [draft-to-ready](../bc-draft-to-ready/body/SKILL.md) through planner closeout; distinct delivery assignments use [named work-item recovery](../bc-ready-to-done/body/source-work-items.md). Only the owning workflow can verify a release or recover a claim. The checkpoint checks per-name attestations against fresh item and dependency data and separates existing claims from proposed new work; it neither persists a second ledger nor runs a workflow.

`next` refuses a line whose order only its author can repair: a Build before its Plan, a second Plan of a batch, a Build that waits for a later one or lists a member before its own prerequisite. It looks across batches and subsets. A prerequisite listed first in one Build stays valid and `resume` returns the other member as waiting. An existing pin is never sent back for an edit: `resume` judges only unresolved members against real closeouts. A pinned Plan can therefore finish while its planned drafts wait for later Builds; refusing there would hold back the very Builds they wait for. [Order trial](../bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md).

A pinned Build is delivered under the drain's [line-delivery.md](../bc-ready-to-done/body/line-delivery.md), which owns order, stops and a stopped member's return. `checkpoint.py` needed no change: it already refuses an active item without its recorded holder. That is why the stop is saved before the holder goes, and why a return commits the holder before `resume`. [Ordered delivery tests](tests/test_ordered_delivery.py) run the sequence on real managed checkouts.

The installed reader validates result shape and bindings. The helper keeps report evidence unchanged through review and cites the decision in the completion outcome. This lets a committed pending report advance without permitting altered findings or a rewritten resolved result. It cannot verify owner messages or external effects.

The approved break model (item 382) keeps old notes readable. Guard consumption, not parsing: a completed break is history, and an unfinished one with text still needs a safe decision checkpoint. Neither a note nor its repair authorizes work.

## Tests

[Installed line](tests/installed-line-results-2026-12-28.md): real runs from copied and symlinked installs without the kernel. [Pressure cases](tests/pressure-installed-line-2026-12-28.md) pair the pages with no skills.

[Entry and recovery trials](tests/pressure-continuation-2026-12-28.md): manual effects, unanswered scope, another live run, interruption and an edited suffix. [Command trials](tests/pressure-command-authority.md) cover the separate [read-only loader](body/command.py). It reads the pinned assignment through the installed index rather than receiving command text from the agent. The reviewed plan hash survives progress writes. Agreement and verification of the resolved target remain caller checks, not properties of the line.

[Guarded invocation trial](tests/guarded-invocation-results-2026-12-28.md): a chat answer starts an owner-only skill on Codex, even when it differs from the saved line, and not on Pi; a script that returns the installed skill and the saved command’s arguments works on both.

[Enrollment, refresh, replica refusal and standalone checkpoints](../bc-setup-project/tests/pressure-sequence-coordination.md): paired trials on disposable copies.

[Indexed carry-on, 2026-12-27](../bc-handoff/tests/pressure-work-entry-2026-12-27.md): This checks discovery without the runner, not an explicit invocation or dispatch.

[Break replay](tests/pressure-breaks-never-hide-work-2026-12-27.md): the new skill saved a decision in the incident and gave only a chat handoff under lock. The old incident run consumed the break. Tested as an isolated copy, not a public install.

[Installed-reader tests](tests/test_checkpoint.py) exercise transitions, protected history, edit order, lock contention, interrupted saves and recovery in temporary projects. Batch cases cover fixed and live selection, blockers, divider edits, advice, interruptions and exact outstanding names. Investigation cases check committed pending → reviewed history, scoped opt-in, exact proposals, no-ops, interruption and release refusal. They do not measure instruction following.

[Paired pressure results](tests/pressure-plan.md): passed on the fifth replay, 2026-12-20: 16 pairs rerun, with the task, documentation, hold, recovered opt-in and race controls carried from the fourth replay on the same body. Earlier replays failed on missing durable stops, premature pins and a missing-source bypass, each fixed in the body. The last failure was a fixture confound: the tester's ban on commits was saved as a project blocker; with that ban labelled as a rehearsal limit in both arms, authorized delivery pinned and resumed only outstanding names while the denied, missing-source and wrong-opt-in controls still stopped. Snapshots are independent, not one uninterrupted run.

## Deploy targets

`scripts/deploy-local-skills.py`, run from the permanent main checkout, links `body/` into `~/.agents/skills/`, `~/.pi/agent/skills/` and `~/.claude/skills/`. Strangers use the [install pack](../../docs/guides/install-packs.md#bc-continue-work-sequence).

| Host | Tried |
| --- | --- |
| Pi | Complete runs with builds, one council command and breaks; loading a saved command. The council was a stand-in; a real one was loaded up to its owner question. |
| Codex | Loading a saved command only, no complete run. |
| Claude Code, OpenCode, others | Nothing. Saved commands stop there. |

Planning steps were tried only with a [scripted review](../bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md); investigations and accepted fixes only up to the [saved decision or handoff](tests/pressure-plan.md).

The five councils are optional `loads` edges. Packs include optional edges, so the pack brings them; installing this skill alone does not. Without one, [command.py](body/command.py) names the missing pack and starts nothing.
