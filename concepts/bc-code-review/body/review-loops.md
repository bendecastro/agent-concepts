## Re-review scope and fixer limits

These two contracts bind whoever reviews or fixes in a fix-and-re-review loop, whatever its role or harness calls it: interactive, `bc-subagent-driven-development` and `bc-pipeline-to-done`.

**Re-review scope.** A fresh reader, replan or resume does not restart review. From the first repeat of each check, review the fixes, open findings and plausible regressions against the original contract (SKILL.md, **Blocking scope**). Widen only for named new evidence, a changed shared assumption, or a binding review requirement. Follow that reason as far as it reaches, including the whole change if it affects the whole change. A local fix alone does not make earlier checks of unrelated scope stale. Keep settled findings closed without new evidence; judge any newly found issue by the same bar as the initial review. State the scope reviewed and approve nothing beyond it. Required independent approvals and loop stops still apply.

**Fixer limit.** A fixer fixes only the cited findings and adds a targeted test for each. When a finding or failing check exposes a **class of failure** (the same mechanism repeated at other sites, such as one logging call among many or one test setup among several that shares the same broken reset), fix every site of that class within Blocking scope found by search and name the search used; fixing sibling sites of the same class is not a change to an unnamed component, though a class whose sites require a redesign still stops and asks. Before the next full gate, run every targeted test that exercises the failing mechanism — found by searching for the mechanism, not only the failing test file name — so the regate does not fail on the next instance. Otherwise stop and ask before a redesign, a change to a component no finding names, or a new interface, and when it disagrees with a finding on evidence return that evidence instead of a fix. Why: a fix that redesigns hands the next re-review a new change that stops convergence, while fixing only the single cited instance leaves the rest of the class to fail the next full gate in batches.

## Review loops: when to stop fixing

This is the one home of the stop rule for every fix-and-re-review loop: interactive, `bc-subagent-driven-development` and `bc-pipeline-to-done`.

After each **blocking review** (one with Critical or Important findings) of the same change or work item, sort its blocking findings:

- **failed fix:** a finding an earlier round named, still reachable;
- **new sequence:** a path no earlier round named (a state, event, ordering, writer or version pairing nobody modelled).

For drain plan checks and review-only steps, report the evidence against each prior finding, including partial recurrences and new paths. The driver applies its bounded replanning progress rule, not implementation fixer counts or a fixed rejection limit. Keep the bookkeeping and stored-state checks below. This grants no standalone dispatch authority.

For implementation and other review loops, apply these stops:

1. **The same finding still reachable after two attempted fixes stops fixing it.** Inside `bc-pipeline-to-done`, defer the unit as its review contract says; elsewhere, ask the owner. The drain also stops at the initial review plus three rework cycles, continuing before that only while material findings are resolved or the failure class materially changes.
2. **Two blocking reviews in a row on new sequences stop the loop for that item.** Dispatch no further fixer. Why: a patch that moves the hole to another sequence needs a different plan. The driver records the stop in one commit following the project's work-item rules:
   - for a correctable in-scope work-item plan in `bc-pipeline-to-done`, write `Replanning: <reason> — decides: agent`; otherwise use `decides: owner`; `git mv` a ready item back to work-drafts, but keep an active item in work-active. Refresh the work index and follow its order rules for the move. Why: a stale plan must leave the ready queue without hiding work already underway;
   - add a `## Replan notes` entry that opens with its date as a heading, `### <YYYY-MM-DD>` (never left out), then: the trigger, naming the reviews and each unmodelled state, event, ordering or version pairing with the outcome it must reach; the driver’s decision or pending owner choice; what you expect to change;
   - keep landed steps ticked, and mark a step whose result is now invalid as superseded;
   - update the `Rounds: <n> blocking reviews, <m> replans` header as in rule 4.

   In the drain, send agent returns through its bounded replanning procedure, not another fixer. Preserve owner stops and defer/cap precedence. Outside that procedure, recommend `/bc-plan-to-pipeline` on the item for code; ask the owner where required by the calling workflow or a reserved decision. Only a fresh explicit post-stop owner instruction can reopen fixing, never override a cap. A standalone reviewer reports the trigger and next action only; no edits, planning dispatch or build.

   **Outside drain replanning, when both reviews covered only a plan**, change what is checked instead of another whole-plan loop. For example, specify forbidden outcomes and independently check a pure model’s expected results on generated histories. If no different check fits, stop. Never silently narrow scope. Why: each whole-plan rewrite can introduce its own new sequences.
3. **One blocking review stops the loop when it finds a new sequence in stored state that more than one writer changes and names that state a Level 3 candidate, or says in other words that those states must be modelled first.** The trigger needs all three: the review blocks; one of its blocking findings is a new sequence in data kept on disk or in a database that more than one writer changes (two programs, processes, machines or versions); and the review names that state a Level 3 candidate (`bc-tdd`'s risk-class line) or says in other words that those states must be modelled first. A `Level 3 candidate:` line in the builder's report alone, single-writer state, or blocking findings that are not new sequences in that state (a typo, a missing test) do not fire it. Apply rule 2 immediately, including its routing and bookkeeping. Start planning with forbidden outcomes and tests of the pure update logic against generated histories of all writers before touching user data. If rule 1 or a drain cap also fires, record both triggers but defer or stop; do not dispatch. Why: another patch cannot verify a missing model.
4. **Count every blocking review on the item's `Rounds: <n> blocking reviews, <m> replans` header,** adding the line at the first one. Use those exact labels even when a count is 0 or 1.

Without work items, record the same facts in the report; no automatic work-item replan.
