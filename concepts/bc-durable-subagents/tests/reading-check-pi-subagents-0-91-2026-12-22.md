# Item 327: pi-subagents 0.91.0 calls, 2026-12-22

**Reading check: pass. [Live probe](probe-pi-subagents-0-91-calls-results-2026-12-22.md): passed after one correction. Stranger end-to-end run: pass, no subagent call refused.**

Compared every changed line in the public text with the item's table and with the installed pi-subagents 0.91.0 package (`package.json` `"version": "0.91.0"`). A reading check covers the extended missing-tool stop because it is one mechanical sentence: one condition, one action.

| Text | 0.91.0 source | Result |
|---|---|---|
| Agents: `subagent_agents({ search })`, `({ agent })`; a plain list stops at 30 | `src/extension/core-tools.js`; `docs/tool-reference.md` | match |
| `subagent_workflow({ script })`; without a source it uses the reply's block | `core-tools.js`: "With no script, file or name, runs this reply's ```js workflow block" | match |
| `timeoutMs` top-level for one child, `options.timeoutMs` for a workflow; no default in an interactive background run, else 30 minutes | `docs/tool-reference.md` `timeoutMs` row; `resolveSingleAgentLaunchTimeout` in `src/runs/foreground/subagent-executor.js` | match |
| `skill`, `outputSchema`, `outputMode` in `options` for one child, direct on a workflow child | `docs/tool-reference.md` § Launch options; `prepareWorkflowLaunchParams` | match |
| `reads` only on a workflow child | absent from the `subagent` fields and option keys; `params.reads` read by the executor | match in source, undocumented; probe row 5 confirmed the workflow child and row 28 the refusal on `subagent` |
| Output capture: a read-only tool allowlist with no direct MCP permits a path binding; shell, undefined or unrecognized tools and direct MCP can select a direct-write footer | `hasOutputWriteCapability` and `injectSingleOutputInstruction` in `src/runs/shared/single-output.js` | match; only the version changed. 0.91.0 also captures the reply of any role with `acceptanceRole: read-only`; the text still judges by tools, so a role with shell keeps parent-save, which 0.91.0 accepts |
| Interrupt a run, then resume it | `docs/tool-reference.md` §§ subagent_stop, subagent_resume | match |
| Resume child two of an ended workflow by the workflow's ID with `index: 1` | `docs/tool-reference.md` § subagent_resume | documented, but refused live (probe row 20); the text now resumes the child by its own run ID |
| A workflow's own ID cannot be interrupted; its child's can | `interruptAsyncRun`: "Interrupt is unsupported for async workflow"; `src/runs/background/run-status.js` prints `Child run:` | match; not in the item's table |
| `subagent_status({ view: "children" })` | `core-tools.js` maps it to `children.list`; heading "up to 10" from `src/runs/background/retained-children.js` | match |
| An `action` field on `subagent` means older than 0.91.0 | 0.91.0's `LAUNCH` has none; the item records that 0.90.0 declares it | match for 0.91.0; 0.90.0 not re-read |

## Search hits

Ran the item's search again after the edits, then a wider one over the whole repository except dated folders, for `runs.all`, `toolBudget`, `timeoutMs`, `checkpointBeforeDeadlineMs`, `acceptanceRole`, `subagent_*`, `async:`, `context: "fork"`, `worktree: true`, `defaultReads` and `action=` forms. The wider search found no other refused call.

1. **Changed by the table.** `bc-council-mode` (`body/SKILL.md` § Roster and step 3, `council-prompt.md`, the `pi.md` line in `CONCEPT.md`), `bc-council-chain` § 1, `bc-council-find-bugs` § Reproduction, `bc-durable-subagents/body/pi.md`, `bc-ready-to-done` § Build and deterministic pre-review gate, and `docs/guides/` `workflows.md`, `harnesses.md` (Pi paragraph) and `pressure-test-harness.md`. Those that still match do so with the new form.
2. **Dated history.** `pi.md`'s 2026-08-18 `children.list` incident; the dated decisions, provenance and test notes in the `CONCEPT.md` of `bc-council-mode`, `bc-durable-subagents`, `bc-ready-to-done` and `bc-swarm`, including this item's own.
3. **Names an old form as refused.** `pi.md` § Fan-out: `subagent` with `action`, and `reads` on `subagent`.
4. **Accepted by 0.91.0 where the text puts it.** `outputSchema` on `runs.all` entries (`bc-council-mode` step 6, `references/pass-contracts.md`), the advice to omit it for external runners (`bc-council-mode` § Roster, `council-prompt.md`), and the launch `skill` list named without a call in `bc-durable-subagents/body/SKILL.md`.
5. **Not a pi-subagents call.** `scripts/stranger-end-to-end.md`, which lists the versions the stranger driver accepts, and the OpenCode row in `docs/guides/harnesses.md`.

Limits: a reading check against source and documentation; it called one form a match that 0.91.0 refuses. The [live probe results](probe-pi-subagents-0-91-calls-results-2026-12-22.md) settle whether 0.91.0 accepts the forms in the probe's table; their Limits list the few that still rest on source or documentation. In the stranger end-to-end run (2026-12-22, commit `a1e6ecc7`, pi-subagents 0.91.0, GPT-6.1 Terra low) every subagent call was accepted the first time: 3 `subagent` launches, one with a deadline and a checkpoint, 4 `subagent_wait`, 1 `subagent_resume`, 3 `subagent_agents` and 2 `subagent_project`. That run launched no workflow, so whether a weaker model copies the workflow and council forms correctly is not shown.
