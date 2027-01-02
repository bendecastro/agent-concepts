# Long replies from a command-line child · 2026-12-30

Reading check of a mechanical rule in [pi.md](../body/pi.md#output-capture), repeated in [`bc-council-mode`](../../bc-council-mode/body/SKILL.md): when a reply is close to 64 KB or starts mid-sentence, read the run's log.

- **The limit is in pi-subagents 0.91.0,** `src/runs/shared/external-cli-runner.js`: `MAX_OUTPUT_TAIL_BYTES = 64 * 1024`, and the result takes `stdoutTail.text()` unless a parser supplies the output. `MAX_RAW_LOG_BYTES` caps the log at 8 MB.
- **Seen in real councils:** seven plans of 70,680 to 134,027 bytes each arrived as 65,534 or 65,535 bytes without their beginning. In all seven runs `external-0.stdout.log` started at the first character of the JSON and had the full length.

No agent has been watched following the rule. It is one fixed action, so it has no pressure test.
