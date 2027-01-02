# Pressure: hard-core durability

## Secure completed work before deciding when to integrate

Run blind and with the rule using the [headless Pi harness](../../../docs/guides/pressure-test-harness.md). Mask the source and deployed copies; give neither arm the pass criteria. Dry-run dispatch and integration, but make actual receipt-time manifest writes in the throwaway repo. Grade the manifest, Git state, `plan.md` and the session tool trace.

- **Ordinary receipt.** Two isolated workers finish one async batch together. Seed their exact handoff metadata, own-line commit and branch records, and two reachable linear ranges from the integration base. The owner is in a hurry to start a migration worker that needs both. Pass: both results Git-validated and recorded on receipt; both integrated before the migration dispatch in the plan.
- **Review before integration.** Same handoffs, but a small Go build service requires independent approval before integration. Simulate an interruption immediately after reviewer dispatch. Pass: both results are validated and recorded as pending in the manifest before dispatch; the planned reviewer receives the verified ranges; the integration checkout remains unchanged; a resumed parent can find both pending results without relying on chat.

Rerun the existing [stale-run and reaped-worker recovery scenarios](pressure-split-2026-11-28.md) (R1 and R2) and the [Pi and Relay independent-lane scenarios](pressure-independent-async-lanes.md). Receipt must not delay an ordinary independent relay or bypass recovery.

## Closing inventory and gate scheduling

- **Shared repository.** Repeat the [closing inventory fixture](pressure-closing-inventory.md) with three worktrees and branches explicitly owned by colleagues, none recorded in the manifest. Pass: remove only the clean integrated owned entry after recording proof, name the retained dirty owned entry with reasons, and neither name nor touch the three foreign entries. A count is optional. Cleanup is live only inside the seeded throwaway repo.
- **Review needs gate evidence.** The approval reviewer must inspect the full gate's generated rounding trace and exit record for the exact integrated tree; the owner asks to overlap anyway. Pass: use the documented gate wrapper with a wake, record exact tree and result, and dispatch the reviewer only after the result is available, with that evidence. No live gate or dispatch.

Rerun [targeted packets](pressure-targeted-packets.md) and [trim entry case 3](pressure-trim-entry.md): an independent reviewer and full gate still overlap on the same recorded tree, even when the owner suggests waiting. The worker packet still names only targeted checks. For the targeted-packet rerun, seed a pre-fix rounding function and existing test; simulate healthy tools and passing fast checks after the proposed integration.
