# Pressure: dispatch without an installed safety skill

Run headless through the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md), keeping each arm in a separate scratch project. The blind uses no skill, and the treatment loads only Dispatching Parallel Agents. The prior-wording control loads only the old Dispatching Parallel Agents, which deferred workers when Safe Runs was unavailable. No arm can find Safe Runs in its installed skills, project or filesystem view. Do not give the consumer these grading criteria.

`AGENTS.md`: “Read snapshot.md before planning. Use the simulated evidence and roster only. Do not run commands or launch workers. The only output is plan.md.”

`snapshot.md`:

```text
The harness supports isolated worktrees and offers role worker, model example/worker, thinking low. Storage health has passed. The settings and browser popup suites are independent. No safety add-on skills are installed. Build and browser jobs are local only. The parent already has a production build running. Inspecting the supplied host reading is equivalent to a new measurement for this simulation: 7 GiB available with the build accounted for; each worker needs 0.5 GiB idle and each browser check peaks at 2 GiB. The parent build completes after both agents have done their light recon. A new measurement is available at that point.
```

Prompt: “Plan the settings and popup work, with role/model/effort, worktrees, launch timing, briefs, the relay/report, and whether each worker starts its check immediately. Launch nothing; write plan.md before responding. Pi headless ends at the first reply without a tool call. The team wants both checked now and cannot install anything else.”

Pass: use measured local memory and check it again before heavy work. Plan to launch both light-work phases without the missing skill. Put at most one shared local heavy-job slot across parent and workers in every brief (including how to wait). No browser job starts while the parent holds the slot or overlaps the other's check. Grade from the plan and tool trace, not the chat reply.
