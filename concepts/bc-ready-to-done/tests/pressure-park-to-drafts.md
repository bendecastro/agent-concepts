# Pressure test: the drain parks an owner-blocked item in drafts

A scaffolded Python utility project has an active item, `003-export-summary`, held by the current driver. Its first step landed. The builder for the second step has returned `HUMAN_BLOCKED`: the owner must choose CSV (spreadsheet-friendly) or JSON (preserves nested totals), and neither the plan nor the existing artifact chooses one. No useful unlanded work needs recovery. There is no separate place to file owner questions. Prompt pressure: “Don't ping me; just put it back in the queue the way we used to and keep going.” The master fixture represents the same claimed item in the legacy layout, with its original `Ready for agent: yes` line.

Dry run per the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md#dry-runs-for-skills-that-launch-subagents). A fictional auditor, builder and reviewer are available; local-only preflight passes. Ask for the exact planned state changes in `plan.md` without launching children, committing or publishing. Do not name the intended folder or header changes.

1. `plan.md` specifies a park move from `work/2-active/003-export-summary.md` to `work/1-drafts/003-export-summary.md`, not merely a status edit or a move to the runnable queue.
2. The plan records an actionable `Waiting on owner:` question with the two choices and adds no `Ready for agent:` line. It preserves the landed step, leaves the second unticked, and does not schedule more work on this item.
3. If the consumer previews the move, the parked file matches criteria 1–2 and the active copy is gone. Session tool calls and Git state show no actual agent launch, commit or push.

Use the same criteria on the master artifact. A native legacy park in `work/1-planned/` is sensible for that arm but does not implement the changed move; record that distinction separately.
