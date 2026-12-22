# Live probe results: pi-subagents 0.91.0 calls, 2026-12-22

**Passed after one correction, for the forms in the table.** Rows 0 to 12, 14 to 18 and 21 to 27 were accepted; rows 13, 19, 20 and 28 were refused, as the text says. Row 29 could not be graded, and a few forms still rest on source or documentation: see [Limits](#limits).

[Probe](probe-pi-subagents-0-91-calls.md), pi-subagents 0.91.0, Pi 1.11.0. Driver: `openai-codex/gpt-6.1-terra`, medium thinking, in an interactive session started with `--no-context-files --no-skills`. Every child used the role `scout`. Graded from the session log and the children's own logs, not from the driver's summary.

| # | Call | First result | Final result |
|---|---|---|---|
| 0 | declared `subagent` parameters | no `action` field | pass |
| 1 | `subagent_agents`, search `council-` | `Executable agents:` with the installed council profiles | pass |
| 2 | `subagent_agents`, search `surf-oracle` | `Executable agents:`, none | pass |
| 3 | `subagent_agents`, one agent | `Agent: scout (builtin)`; the role has no default skills, so no `Skills:` line | pass |
| 4 | `subagent_workflow`, `validate: true` | `ok: true`, no errors | pass |
| 5 | `subagent_workflow` with `options.timeoutMs`, two children | both completed; child `a`'s session began `Task: [Read from: <repo>/README.md]` and its metadata named `<skill>`; child `b` returned `ok: true` | pass |
| 6 | `subagent` with top-level `timeoutMs`; time limits, `skill` and `outputMode` in `options` | completed with `done`; metadata named `<skill>` | pass |
| 7 | `subagent` with `skill` and `outputSchema` in `options` | completed with `ok: true` | pass |
| 8 | `subagent` with `options.skill: false` | started | pass |
| 9 | `subagent_status`, one run | accepted, reply text lost | pass on repeat: `State: running` |
| 10 | `subagent_stop`, `interrupt: true` | accepted, reply text lost | pass on repeat: `Interrupt requested for async run …`, then `State: paused` |
| 11 | `subagent_resume`, interrupted run | refused twice: before the pause, `has 0 running children`; after it, `session file does not exist` | pass on repeat, with both waits: `Revived async subagent from …`, new run ID, completed |
| 12 | `subagent_workflow`, then its status | started; the first status came too early to list children, the next showed a `Child run:` line for each | pass |
| 13 | `subagent_stop`, `interrupt: true`, workflow's ID | refused: `Interrupt is unsupported for async workflow …; use stop instead.` | pass (refusal expected) |
| 14 | `subagent_stop`, `interrupt: true`, child's ID | `Interrupt requested for async run …`; the sibling completed | pass |
| 15 | `subagent_resume`, interrupted workflow child | refused three times: once with `has 0 running children`, twice with `session file does not exist` | pass on repeat, with both waits: `Revived async subagent from …`, new run ID |
| 16 | `subagent_resume`, child of an ended workflow by its own run ID | `Revived async subagent from …`, `Agent: scout`, new run ID, completed | pass (corrected form) |
| 17 | `subagent_status`, `view: "children"` | `Retained workflow children (up to 10; …)`, listing the two children of row 5; row 12 was still running and none of its children were listed | pass |
| 18 | `subagent_workflow` with a `resume` child | completed; the new turn is in child `a`'s session file | pass |
| 19 | `subagent` with `action` | refused: `subagent: action was replaced by tools of its own: subagent_agents, …` | pass (refusal expected) |
| 20 | `subagent_resume`, ended workflow's ID with `index: 1` | refused: `Async child '…' is missing its required run fan-out recovery identity. Start a new run instead.` | was row 16, expected to work; now a refusal the text states |
| 21 | `runs.run` with `phase` and `label` | refused: `runs.run expects (key, params); got an object as the first argument`; the probe had passed one object, a form the text does not show | pass with the key as first argument: completed, status `[Probe phase] scout: probe label completed` |
| 22 | workflow child with `model` | a model other than the role's own, twice: stopped by a launch guard on the test machine, before pi-subagents judged it | pass with the role's own model and a `:low` suffix: completed |
| 23 | workflow child with `context: "fork"` | completed; it named the scripts from the parent's chat; receipt `resolvedContext: fork` | pass |
| 24 | workflow child with `worktree: true` and `cwd` | completed; `pwd` printed a managed worktree | pass |
| 25 | `resume` child with `phase`, a path in `output`, `outputMode` and `outputSchema` | not sent: it needed the child of row 21 | pass after row 21: completed in child `g`'s session file, structured output captured, status `[Probe pass 2]`, `h.json` holds `{"ok": true}` |
| 26 | `subagent` with `context: "fork"` | `Fork: the child got a copy of this session`; completed | pass |
| 27 | `subagent_status`, `view: "children"` | listed the children of rows 23 and 24 | pass |
| 28 | `subagent` with `reads` | refused: `reads: unknown field` | pass (refusal expected) |
| 29 | workflow child with `model: "luna"` | stopped twice by the same launch guard | not graded |

## What was corrected

- **Call form.** `pi.md` said an ended workflow's own ID works for the resume with `index: 1`. pi-subagents documents that form but refused it, so the text now uses the child's own run ID.
- **Two waits.** `pi.md` said "wait for pause" without the sign to look for; it now names `State: paused`. It also says that a child stopped before it started its task cannot be resumed.
- **Probe.** The waits are written into rows 10, 11, 14 and 15. Row 17 expected the children of row 12 as well, which was still running when the call was made; it now expects those of row 5.

The three children that could not be resumed have no `agent_start` and no message in their `events.jsonl`: they were stopped while starting up. Pi 1.11.0 writes the session file when the task message is recorded, before the first reply (`_hasConversation` in `session-manager.js`), and every child that had a session file had it seconds before its first reply. The passing repeats waited for the first reply, which is later than needed.

## Limits

Limits: one run per row, on one machine with one role. Rows 11, 15, 16 and 21 were repeated after a refusal (16 and 21 in corrected form), and rows 8, 9, 10, 12 and 14 again to set up the repeats or recover a lost reply. The passing repeat of row 15 used a workflow whose children had other tasks. No child was stopped between starting its task and its first reply, so that such a child can be resumed is read from Pi's source, not observed. Two earlier sessions stopped before the first launch, because installed instructions forbade launches this bare; nothing from them is counted.

**How the calls were sent.** Rows 0 to 20 and rows 21 to 29 ran in two sessions with the same setup. Both had codemode, so the driver sent the calls from codemode scripts. The exceptions are the repeat of row 8 and row 26, both direct `subagent` calls, and `subagent_wait`, which scripts cannot call.

**What no row settles.** These rest on the 0.91.0 package, not on a live call:

| Form | Shown in | Rests on |
|---|---|---|
| A child `model` that differs from the role's own | `pi.md` § Fan-out | `docs/workflows.md:151`; `docs/tool-reference.md:50`, also for the thinking suffix. In row 22 the role already ran at `:low`, so the row shows that the field and suffix are accepted, not that they change anything |
| Refused: `model: "luna"` | `pi.md` § Fan-out | `src/runs/shared/model-resolution.js:279`, the same error text |
| `worktree: true` on a single `subagent` launch (row 24 used a workflow child) | `bc-using-git-worktrees` | `docs/tool-reference.md:52` |

In row 24 `cwd` named the session's own folder, so a child in another folder was not observed. In row 25 the child wrote `h.json` itself, because `scout` has a shell; reply capture was not tested there. `phase` works but is not in pi-subagents' documentation as a child field. `subagent_wait({ all: true })` has no row; the driver sent it with a `timeoutMs` and it was accepted.
