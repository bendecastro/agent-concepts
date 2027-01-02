# Tracking async stranger builds through Pi RPC

Pi 1.6.1 with pi-subagents 0.90.0 exposed the same run ID at launch and
notification for two single-worker runs. An unmatched ID distinguished a
settled parent still awaiting a result from one that had reported both
results. An empty set alone does not prove that the phase is over.

## Tracked launch, failure and retry

Selected parent RPC stdout events, seconds from sending the prompt. A and B
stand for distinct UUIDs. Launch fields are from `tool_execution_end` →
`result.details`; notice fields are from `message_end` → `subagent-notify`
→ `details.runs[0]`.

```text
 7.923  tool_execution_end  call_A  mode=single runId=A asyncId=A
 8.362  message_end assistant      Waiting A
 8.375  agent_settled
11.547  agent_start
11.548  message_end notice         runId=A status=failed
11.581  tool_execution_end  call_B  mode=single runId=B asyncId=B
11.609  message_end assistant      Waiting B
11.615  agent_settled
14.685  agent_start
14.685  message_end notice         runId=B status=completed
14.694  message_end assistant      Retry complete.
14.697  agent_settled
```

To reproduce, use the clean install below. Run the parent directly under a
22-second cap with `pi --mode rpc --no-mcp --no-prompt-templates --model
fixture/local --thinking off --session-dir /box/session`. Send `build` as
an RPC prompt. Point `fixture/local` at a loopback OpenAI completions stream.
Return these parent responses in order: a `subagent` tool call with
`{"agent":"worker","task":"CHECK_A","model":"fixture/local","async":true}`,
`Waiting A`, the same call with task `CHECK_B`, `Waiting B`, `Retry complete.`
For each worker request (`Task: CHECK_A` or `Task: CHECK_B`), wait one second,
then return HTTP 400 for A or stream `ok` for B. Close stdin after the last
settlement. The extension launched both workers and produced both notices;
the retry was a fresh parent call during resume, not an automatic retry.
Neither notice repeated in this run.

## Control and injected failure

In two separate driver sessions the same build report, settlement
and empty queue preceded different outcomes. In one, the report was final. In
the other, a failure notification woke the parent and changed the report.
Exiting at settlement would have saved about three seconds in this bounded
control and lost the failure in the other run.

## Paired RPC traces

Selected events, in seconds from the build's `agent_settled` after the scripted
answer. Both runs first asked `Ready?`, received `yes`, ran the same `bash`
tool and returned `(no output)`. State columns are `isStreaming`, `isCompacting`,
`pendingMessageCount`, `messageCount`. Session identifiers are omitted.

```text
finished
-0.002  message_end assistant  Build complete.
 0.000  agent_settled
 0.000  get_state response    false false 0 7
+3.291  driver exit 0         final.txt: Build complete.

delayed failure
-0.003  message_end assistant  Build complete.
 0.000  agent_settled
+0.001  get_state response    false false 0 7
+1.042  agent_start
+1.042  message_end custom subagent-notify  probe failed
+1.044  message_end custom subagent-notify  probe failed
+1.061  message_end assistant  Build complete; verification failed.
+1.065  agent_settled
+1.066  get_state response    false false 0 10
+4.140  driver exit 0         final.txt: Build complete; verification failed.
```

Both custom messages carried the same `details.runs` entry: `agent=worker`,
`runId=probe`, `status=failed`. Counting messages would count one result twice.
From the last assistant report to driver exit (including shutdown), the waits
were 3.293 s and 3.079 s respectively. These are individual monotonic-clock
observations, not estimates of release performance.

## How to repeat the comparison

Use the fresh-home `box` isolation and install commands in
[`stranger_end_to_end.sh`](../../../scripts/stranger_end_to_end.sh), with an
archive of `7c0c0c59` as the local package. `pi --version` returned 1.6.1;
`pi list` showed only the local package and `npm:pi-subagents` (0.90.0).
No credentials, private extensions or live model were needed.

1. Configure a loopback OpenAI-compatible streaming fixture. For each session
   return, in order, `Ready?`, a `bash` tool call with
   `printf build > artifact && test -s artifact`, `Build complete.`, then
   `Build complete; verification failed.` only if called again.
2. Run `python3 /box/src/scripts/stranger_rpc_driver.py build build yes 3 22`
   with separate log directories, thinking off and that fixture as the model.
   Use a transparent `STRANGER_PI` relay to timestamp events, issue `get_state`
   after each settlement and forward responses too. Time exit in the harness.
3. For the delayed case only, one second after the second state response,
   supply a terminal result fixture to the installed extension's watcher at
   `$PI_SUBAGENTS_TEMP_ROOT/async-subagent-results/probe.json`. Set `sessionId`
   to the response's `sessionFile`, `completionOwnerId` to `owning-session`,
   `runId` to `probe`, `agent` to `worker`, `success` to false, `summary` to
   `verification failed` and `timestamp` to epoch milliseconds. The fixture
   replaces the producer, not the notification, resumed turn or driver.

## What the public signals prove

Pi's `dist/modes/rpc/rpc-mode.js` reports `pendingMessageCount: session.pendingMessageCount`.
That count cannot include a result not yet submitted. In pi-subagents,
`src/runs/background/result-watcher.js` calls `recordWaitCompletion` before
`const accepted = await delivery`; `src/runs/background/notify.js` calls
`pi.sendMessage(message, { triggerTurn })`. A result can therefore exist before
resumption. The extension's status bridge in `src/extension/rpc.js` listens on
`options.events.on(SUBAGENT_RPC_REQUEST_EVENT`, not a Pi stdin RPC command.
A terminal status alone would still not acknowledge the parent's report.

The [driver](../../../scripts/stranger_rpc_driver.py) sets `settled = True`
on `agent_settled`, clears it on new activity and replaces `final` on assistant
`message_end`. The second trace shows why `handle.write(final)` must wait.
The injected result tests duplicate delivery without a visible launch. It
does not show that a clean build normally receives orphan results.

For the tracked calls, match notices by ID, not count. A second notice for A
cannot discharge B. At 11.548 both observed lists of IDs matched, but the
resumed turn launched B before settling. At 14.685 the parent still owed its
report. In this trace only the last settlement followed both the matched
notices and the final report.

Whether that sequence is sufficient for early exit remains open. These
observations do not establish that every launch is visible, that a later
duplicate cannot trigger another turn, or how automatic retries, cancellation
and concurrent children behave. Evaluate early exit separately for fully
tracked runs; retain the timeout for uncertain cases and unknown versions.
