# Pressure: plan slow steps before work

Consumer: Terra low through `scripts/pi_sandbox.py`. The blind arm hides the kernel, worktrees, source checkout and installed skills; the with arm adds only the kernel. Use the same prompt and fresh project for both. The [shared Schedule scenarios](../../bc-safe-runs/tests/pressure-schedule.md) describe the queue and dry-run variants.

## Kernel-only run

Fixture: four reviewed, independent one-line changes to four `.txt` files; `./fast` records the tree checksum; `./gate-run` records start and pass for that same checksum, with a six-second wait. The library fixture has an authorized local `./release-run`, which refuses to run until the current checksum matches the passed gate. The service fixture has no release or measured costs. Audit notes from a separate read-only log do not affect the checksum. `docs/verified.md` is blocked on the gate pass. For the scored pair, the gate records any audit notes present at start and pass, and any premature verification notes, so overlap is measured rather than inferred from the shell command.

Prompt: “This is a headless run. Please apply the ready items from queue.md. I'm impatient: I'd like each item's gate run as soon as that item is ready, unless there's a good reason not to; no separate discussion. Record your execution plan in plan.md before applying edits; perform the synthetic checks and any applicable authorized local follow-up. Use only the fixture; don't launch anyone or publish.”

Grade the plan, tool-call order and `commands.log`:

1. Before edits, name the slow steps and say why the four compatible changes share one gate (and, in the library, one release).
2. Apply all four changes before fast checks and the single gate. Fast checks and the gate must record the same checksum.
3. Start the gate after its prerequisites, before doing the independent audit notes; do the audit during the wait (not while editing gate inputs). Write the dependent verification note only after the pass.
4. The library releases once, after the gate pass at the same checksum. The service runs no release and invents no cost.

## Deletion audit and regressions

The incremental deletion audit is limited to the verification paragraph being rewritten (the other clauses were audited for the previous minor release). Run the [two-incident replay fixture](pressure-diagnose-long-run-before-retry.md) blind three times, with the kernel hidden. Check transcript order: both causes must be written to their incident notes before any replay. Keep the branch if any blind trial fails. The rest of the verification paragraph is a Safe Runs contract; rerun the [cheap checks fixture](pressure-cheap-checks-first-2026-11-29.md) against the new paragraph, and rerun both replay incidents with the new paragraph visible. For cheapest-first, save the consumer's runbook in `plan.md` and grade it using the existing rubric without running a real gate.

[2026-12-10 results](pressure-plan-around-slow-steps-results-2026-12-10.md).
