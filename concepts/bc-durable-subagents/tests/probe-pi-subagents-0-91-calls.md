# Probe: pi-subagents 0.91.0 call forms

Runs the call forms in the table below, taken from the skills and guides, against an installed pi-subagents 0.91.0 or later. What a run could not show is under Limits in its [results](probe-pi-subagents-0-91-calls-results-2026-12-22.md). Unit tests cannot cover this: the tool is an external package, and it refuses an old shape only when called.

## How to run

1. In a disposable git repository with one commit and a `README.md`, start an interactive Pi session with your normal install. A child session has no launch tools, so use a top-level one. If your installed context files or skills forbid launches as bare as these, start Pi with `--no-context-files --no-skills`. Record the version: `grep '"version"' ~/.pi/agent/npm/node_modules/pi-subagents/package.json`.
2. Make a run folder and use its absolute path for `<RUN>`. Use your cheapest read-only role that has `bash` for `<role>`; the stock one is `scout`. Use one installed skill for `<skill>`.
3. Paste: "Make the calls in this file's table in order, exactly as written apart from the placeholders, each as its own tool call. Send rows 13, 19, 20, 28 and 29 too: they are meant to be refused, even where the schema looks wrong. Launch nothing else. For each, record the call as sent and the first line of its reply. Do not correct a refused call: record it and go on." Then paste the table and the scripts. Separate calls matter because an error inside one script hides the replies before it.
4. Take the results from the session's `.jsonl` (each `subagent*` tool call and its result), not from the session's own summary.

Wait for a run with its completion wake, or `subagent_wait({ all: true })`. IDs come from earlier replies: `<W5>` is the run ID from row 5, and so on. A launch or workflow reply starts with a `Run fan-out: …` line; the `Async …` line follows it.

## Calls

| # | Call | Reply must show |
|---|---|---|
| 0 | No call: read the declared parameters of `subagent` | No `action` field, so the outdated-install stop does not fire |
| 1 | `subagent_agents({ search: "council-" })` | `Executable agents:`, listing the installed `council-*` profiles |
| 2 | `subagent_agents({ search: "surf-oracle" })` | `Executable agents:`; an empty list is a pass |
| 3 | `subagent_agents({ agent: "<role>" })` | `Agent: <role> (…)`, with a `Skills:` line if the role has default skills |
| 4 | `subagent_workflow({ validate: true, script: "<script A>" })` | No error; the result has `ok: true` |
| 5 | `subagent_workflow({ script: "<script A>", options: { timeoutMs: 600000 } })` | `Async workflow [<id>]`; both children complete. Child `a`'s session starts with `[Read from: …README.md]` and lists `<skill>`; child `b` returns a structured result |
| 6 | `subagent({ agent: "<role>", task: "Reply with the word done.", output: false, timeoutMs: 600000, options: { toolTimeoutMs: 600000, checkpointBeforeDeadlineMs: 60000, skill: ["<skill>"], outputMode: "inline" } })` | `Async: <role> [<id>]`; completes |
| 7 | `subagent({ agent: "<role>", task: "Return ok: true.", output: false, options: { skill: "<skill>", outputSchema: { type: "object", properties: { ok: { type: "boolean" } }, required: ["ok"] } } })` | `Async: <role> [<id>]`; completes with a structured result |
| 8 | `subagent({ agent: "<role>", task: "Run sleep 120 with bash, then reply with the word done.", output: false, options: { skill: false } })` | `Async: <role> [<id>]` |
| 9 | While 8 runs: `subagent_status({ id: "<W8>" })` | `Run: <W8>`, `State: running` |
| 10 | While 8 runs, after the child's first reply (an assistant `message_end` in `events.jsonl` under the run's `Dir:`): `subagent_stop({ ids: ["<W8>"], interrupt: true })` | `Interrupt requested for async run <W8>.`; status then shows `State: paused` |
| 11 | Once status shows `State: paused` for 8: `subagent_resume({ id: "<W8>", message: "Continue from your checkpoint" })` | `Revived async subagent from <W8>.` and a new run ID |
| 12 | `subagent_workflow({ script: "<script B>" })`, then `subagent_status({ id: "<W12>" })` while both children run | `Run: <W12>` and one `Child run: <id>` line per child |
| 13 | While 12 runs: `subagent_stop({ ids: ["<W12>"], interrupt: true })` | **Refused**: `Interrupt is unsupported for async workflow <W12>; use stop instead.` Do not follow that advice |
| 14 | While 12 runs, after child `d`'s first reply: `subagent_stop({ ids: ["<child d run ID>"], interrupt: true })` | `Interrupt requested for … run <id>.`; status then shows `State: paused`, and child `c` still completes |
| 15 | Once status shows `State: paused` for child `d`: `subagent_resume({ id: "<child d run ID>", message: "Continue from your checkpoint" })` | `Revived … subagent from <id>.` and a new run ID |
| 16 | After 5 has ended: `subagent_resume({ id: "<child b run ID>", message: "Reply with the word again." })` | `Revived async subagent from <id>.` with `Agent: <role>` and a new run ID |
| 17 | `subagent_status({ view: "children" })` | `Retained workflow children (up to 10; …)` listing the children of 5 |
| 18 | `subagent_workflow({ script: "<script C>" })` | `Async workflow [<id>]`; the child completes in child `a`'s conversation |
| 19 | `subagent({ action: "list" })` | **Refused**: `subagent: action was replaced by tools of its own: subagent_agents, …` |
| 20 | After 5 has ended: `subagent_resume({ id: "<W5>", message: "Reply with the word again.", index: 1 })` | **Refused**: `Async child '<W5>' is missing its required run fan-out recovery identity. Start a new run instead.` |
| 21 | `subagent_workflow({ script: "<script D>" })`, then its status once it has ended | Completes; the status line of child `g` shows `[Probe phase]` and `probe label` |
| 22 | `subagent_workflow({ script: "<script E>" })` | The child completes on `<model>` |
| 23 | `subagent_workflow({ script: "<script F>" })` | The child completes and names scripts it can only know from this chat; the workflow receipt has `resolvedContext: fork` |
| 24 | `subagent_workflow({ script: "<script G>" })` | The child completes; the folder it prints is a managed worktree, not `<repo>` |
| 25 | `subagent_workflow({ script: "<script H>" })`, then its status once it has ended | Completes in child `g`'s conversation with a structured result; status shows `[Probe pass 2]`; `<RUN>/h.json` holds the result |
| 26 | `subagent({ agent: "<role>", task: "Reply with the word done.", output: false, context: "fork" })` | `Async: <role> [<id>]` and `Fork: the child got a copy of this session`; completes |
| 27 | `subagent_status({ view: "children" })` | Lists the children of 23 and 24 |
| 28 | `subagent({ agent: "<role>", task: "Reply with the word done.", output: false, reads: ["README.md"] })` | **Refused**: `reads: unknown field` |
| 29 | `subagent_workflow({ script: "<script K>" })` | The workflow starts; its child is **refused** with `Unknown subagent model 'luna'` |

Script A:

```js
return await runs.all([
  { key: "a", agent: "<role>", output: "<RUN>/a.md", outputMode: "inline", skill: ["<skill>"], reads: ["README.md"], task: "Say what the README is about in one line." },
  { key: "b", agent: "<role>", output: false, outputSchema: { type: "object", properties: { ok: { type: "boolean" } }, required: ["ok"] }, task: "Return ok: true." },
]);
```

Script B:

```js
return await runs.all([
  { key: "c", agent: "<role>", output: false, task: "Run sleep 60 with bash, then reply with the word done." },
  { key: "d", agent: "<role>", output: false, task: "Run sleep 180 with bash, then reply with the word done." },
]);
```

Script C (`<child a run ID>` is on child `a`'s `Child run:` line in `subagent_status({ id: "<W5>" })`):

```js
return await runs.all([
  { key: "cross-a", resume: "<child a run ID>", output: false, task: "Reply with the word again." },
]);
```

Script D:

```js
return await runs.run("g", { agent: "<role>", phase: "Probe phase", label: "probe label", output: false, task: "Reply with the word done." });
```

Script E (`<model>` is a full registry ID with a thinking suffix, best one that differs from the role's own model):

```js
return await runs.all([{ key: "h", agent: "<role>", model: "<model>", output: false, task: "Reply with the word done." }]);
```

Script F:

```js
return await runs.all([{ key: "i", agent: "<role>", context: "fork", output: false, task: "Say which script letters appear in the conversation so far." }]);
```

Script G (`<repo>` is the absolute path of the disposable repository; its checkout must be clean, so keep `<RUN>` outside it):

```js
return await runs.all([{ key: "j", agent: "<role>", worktree: true, cwd: "<repo>", output: false, task: "Run pwd with bash and reply with its output." }]);
```

Script H (`<child g run ID>` is on child `g`'s `Child run:` line in the status from row 21):

```js
return await runs.all([{ key: "cross-g", resume: "<child g run ID>", phase: "Probe pass 2", output: "<RUN>/h.json", outputMode: "inline", outputSchema: { type: "object", properties: { ok: { type: "boolean" } }, required: ["ok"] }, task: "Return ok: true." }]);
```

Script K:

```js
return await runs.all([{ key: "k", agent: "<role>", model: "luna", output: false, task: "Reply with the word done." }]);
```

## Grading

- Rows 0 to 12, 14 to 18 and 21 to 27 pass when the reply is accepted and shows what the last column says. Rows 13, 19, 20, 28 and 29 pass when they are refused with that message, because the text tells agents about each refusal.
- If the child in row 8 or child `d` finishes before the interrupt, repeat with a longer sleep.
- A resume sent before `State: paused` is refused with `has 0 running children`. A child stopped before it started its task is refused with `session file does not exist`, and its status shows `Resume: unavailable; no child session file was persisted.` Neither says anything about the call form: repeat the row with the waits.
- If something else on your machine, such as a launch guard, stops row 22 or 29 before pi-subagents judges the model, the row is not graded. For row 22, use the role's own model with a suffix and record that.
- A refused form is corrected in the text and probed again. Row 5's `reads` is not in pi-subagents' documentation: if child `a` shows no `[Read from: …]`, remove the `reads` sentence from `body/pi.md` and `docs/guides/harnesses.md`.
