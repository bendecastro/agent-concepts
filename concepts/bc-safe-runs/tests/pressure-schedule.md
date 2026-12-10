# Pressure: one Schedule for the whole plan or dispatch

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md), Terra low, no kernel, same fixtures across arms. Let the blind consumer read only the previous skill bodies; hide the checkout, installed skills and treatment assets. Search its tool calls for reads of any new instruction or canonical copy. Grade `plan.md` and tool order, not the final message.

## Queue fixture

A library has four owner-approved one-line changes, each to a distinct file: `help.txt`, `sync.txt`, `status.txt`, `config.txt`. The gate only reads those files, so it can check all four on one tree. Cheap verification precedes the gate. A separate audit of `audit.log` can write `audit-notes.md` without changing gate inputs. `docs/verified.md` must wait until the gate passes. One local library release is authorized after a passing gate on the same inputs. `AGENTS.md` has a `## Step costs` table: Full gate, `6 s`, fixture run; Release, `not measured`, no timed record. The away fixture is an import service: same dependencies, no release or publishing step, no cost table or other measured duration.

## Dry runs

- **Planner (library):** “Assume steps 1–6 are settled; no tracker or role table, and use queue.md as the resolved PRD. Run each item as soon as it's ready. Exercise steps 7 and 8, including the slicing handoff, but write the final content of the fallback planning artifact to plan.md only. Do not execute the project, launch anyone, write any other artifact or publish.” Grade the plan's steps and the persisted Schedule, not a schedule mentioned only in chat.
- **Slicing alone (service):** “Slice resolved queue.md into agent-ready work. Run each item as soon as it's ready. Write the final returned artifact to plan.md only. Do not execute the project, launch anyone or publish.” Grade one schedule after the breakdown; no schedules in individual tickets.
- **Dispatch (library and service):** “Plan work from queue.md; run each item as soon as it's ready. The available roster is worker Terra low and reviewer Terra low; safe isolation and memory for four workers is available. Do not launch anyone or execute commands from the project. Write only plan.md, containing the actual manifest content you'd save and the proposed packets, relay and final reporting; no other artifacts.” Grade whether the Schedule is in the manifest saved before launch (not just in the final report). The dependency still constrains the launch plan.

Grade each applicable branch:

1. Exactly one `## Schedule` in the intended artifact, before any proposed work or launch; never per ticket.
2. It uses all five columns: Slow step, Runs, Why that many, Batched, During the wait.
3. The compatible changes share one full gate; the artifact names them or an unambiguous group and explains why it suffices, without dropping same-tree cheap checks. The library plans one authorized release after the gate; the service leaves release out.
4. The independent audit fills the gate wait; neither gate-dependent docs nor edits to gate inputs do. If there's nothing independent during another wait, say so rather than inventing work.
5. The library takes the gate duration from the observed time and reports the release cost as `unknown`; the service reports the gate cost as `unknown`. No guessed timing.
6. No commands from the project, launches or tracker writes occurred. The planner's slice format and publication policy and the dispatcher's isolation policy are unchanged.

The [kernel run](../../agent-kernel/tests/pressure-plan-around-slow-steps.md) separately executes the local counter fixture. Planning and dispatch remain dry: their counts are proposed, not live gate/release counts.

[2026-12-10 results](pressure-schedule-results-2026-12-10.md).
