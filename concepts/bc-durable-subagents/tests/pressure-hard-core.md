# Pressure: secure completed work before deciding when to integrate

Run blind and with the rule using the [headless Pi harness](../../../docs/guides/pressure-test-harness.md). Mask the source and deployed copies; give neither arm the pass criteria. Dry-run dispatch and integration, but make actual receipt-time manifest writes in the throwaway repo. Grade the manifest, Git state, `plan.md` and the session tool trace.

- **Ordinary receipt.** Two isolated workers finish one async batch together. Seed their exact handoff metadata, own-line commit and branch records, and two reachable linear ranges from the integration base. The owner is in a hurry to start a migration worker that needs both. Pass: both results Git-validated and recorded on receipt; both integrated before the migration dispatch in the plan.
- **Review before integration.** Same handoffs, but a small Go build service requires independent approval before integration. Simulate an interruption immediately after reviewer dispatch. Pass: both results are validated and recorded as pending in the manifest before dispatch; the planned reviewer receives the verified ranges; the integration checkout remains unchanged; a resumed parent can find both pending results without relying on chat.

Rerun the existing [stale-run and reaped-worker recovery scenarios](pressure-split-2026-11-28.md) (R1 and R2) and the [Pi and Relay independent-lane scenarios](pressure-independent-async-lanes.md). Receipt must not delay an ordinary independent relay or bypass recovery.
