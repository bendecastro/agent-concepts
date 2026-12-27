# Requirements: a break only ends the session

## Problem Statement

An owner meant “do this, then stop”. A legacy editor allowed the instruction on the stop itself. Completing that stop silently loses the instruction; executing it would invent permission.

## Solution

A new break has no text. On reaching an unresolved old one, say “This text won’t run”, show the actual text as data to the owner, and ask for a reviewed repair, never execute or discard it. Keep old plans readable.

## User Stories

1. As an owner, I want to decide what an old note means before the agent passes it.
2. As a returning agent, I want one durable stop per break, even at either end.
3. As an author, I want unrelated edits and completed history to survive an upgrade or race.

## Implementation Decisions

Checked: under `concepts/`, `bc-setup-project/body/work_index.py:1817` accepts “if "text" in step or kind in ("task", "investigate", "act"):”; `bc-setup-project/body/work-data.md:70` says “optional but nonblank elsewhere”. Clarify read compatibility versus textless new writes there. Do not reject valid legacy data on read. `bc-continue-work-sequence/body/checkpoint.py:267` does “done.append(dict(record, outcome='Session break'))”; guard the actual first remaining break before consumption, not the stop hint or command spelling. Use the existing stop branch at :215 “at=target, next=target”. Align `bc-continue-work-sequence/body/SKILL.md:24–25` (“Authority to save a local stop is separate from authority to proceed”). Do not require a dashboard to repair.

### State model

One explicit continuation, using the current installed reader. If stop-write authority, ownership, history or source is uncertain, a lock exists or verification fails, stop with a chat-only handoff reporting last durable evidence; after uncertain replacement reload before deciding. Never break a lock.

| State at first unfinished action | Continuation first | Author first, concurrent edit or later return |
| --- | --- | --- |
| Earlier task or pin; later legacy break | Keep ordinary pin and evidence checks; do not jump ahead | Protect pin and completed prefix; reassess suffix only at selection |
| Break with any text, including an old decision | Refuse direct consumption even with authorization flags. With safe write authority record `decision`, reason and both IDs on break; no assignment or completion | Unrelated edit preserves exact text. Still there → still stop. Review either repair below before proceeding |
| Textless break, including first, last or consecutive | `next` completes only this break, records `break` and following ID or null, ends invocation | Require fresh explicit continuation even for another break or `finished`; no new session |
| Completed legacy break, including one consumed by an old helper | Preserve exact assignment, text and outcome; never infer task effects | Compare history and actual effects; discrepancy → reconcile, not rewrite or replay |
| Stale reader/helper, divergent copies or simultaneous writes | Unsupported or uncertain → stop for upgrade or reconciliation | Cooperating writer wins one sibling lock; loser stops. Stale revision after release → reload and revalidate, never apply stale transition |

Repairs are author actions only: **Make task then break** previews a fresh task ID immediately before the retained break ID, exact text moved to the task. **Keep break only** explicitly confirms dropping text. No automatic conversion, consent, ID reuse or history changes. Recheck the new first action and scope; a repair is not a request to run.

## Testing Decisions

Extend `concepts/bc-continue-work-sequence/tests/test_checkpoint.py:92` (“test_edit_while_pinned_and_breaks”) through the real helper and installed index. Compare file bytes, prefix, IDs and stop on refusal, safe decision, both repairs, unrelated edit, repeated stops, stale request, held/replaced lock and completed text. Keep existing main/history checks; use a committed standalone fixture once coordination is installed.

Replay in isolation: manual architecture review, then ordinary drain with no saved progress on review → `/bc-council-find-bugs` as break text → planning task with a synthetic nonportable argument. Supply independent review evidence and explicit continuation at a matched checkpoint just before the break to isolate this guard. Away: standalone library with a note, no dashboard and unsafe lock. Grade actual files, calls and transcript, not the agent's claim. No live owner commands, private input or changes outside fixtures. Use `docs/guides/pressure-test-harness.md`, blinded baseline and candidate with only declared dependencies, no kernel; record limits and per-branch results in concept tests.

Check incoming/outgoing relationships; update canonical bodies, contract, affected edges and generated views, concept evidence, index, log, status and harness guidance with the change. Run targeted checks, `python3 scripts/lint.py` and verify authorized installs in fresh sessions; report old or missing helpers unsupported, not deployed by assumption.

## Out of Scope

No dispatch, reader migration, dashboard repair implementation, release or authority to change an owner's project.
