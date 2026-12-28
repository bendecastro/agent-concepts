# Reading check: two rules in saving.md, 2026-12-28

Read [saving.md](../body/saving.md) against `checkout_status.py`. These rules have no trial; the rest is in the [saving trials](pressure-saving-results-2026-12-28.md).

- **Own run holds the checkout.** A drain in `safe` files a follow-up. The second paragraph ("Skip this page if your own run holds the checkout") sends it back to that run's steps before any command. Without it, step 1 would name its own run and make it wait for itself. Pass.
- **A refusal that names no run.** With no status file the helper says `phase unknown` and "use authorized setup" or "recover the original run from its manifest"; on another machine it gives the policy's remedy. None of these prints `{"phase": "idle"}`, `phase idle` or the busy message, so step 1 ends at "Anything else": wait, never repair or initialize. Step 3 passes on "the reason and remedy the command gave". Pass.

Also read: a checkout that is `idle` but holds someone else's change refuses with `phase idle`. Those are not files the agent wrote, so it waits and step 3 has it name the paths. Pass.

Result: pass. This is a reading check, not a model run.
