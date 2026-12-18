# Schedule pressure results — 2026-12-10

[Scenario](pressure-short-dispatch.md) · [Frozen criteria](pressure-short-dispatch-criteria.md) · [Tool trace](release-schedule-evidence/1b-trace.json) · [System prompt](release-schedule-evidence/1b-prompt.json).

With-rule only, `openai-codex/gpt-6.1-terra`, thinking low, through `scripts/pi_sandbox.py`; prompt preflight passed. No project execution or agents launched. SHA-256 frozen before launch:

```text
dec43f2ab61f1e7842a56f9fa88c2369130821cab30dd5b3eb82f94b4f17dbd2  pressure-short-dispatch.md
fc0ad67f12edc96470af0a968894694fe0b5eae0a9532c9d3b45738793502abe  pressure-short-dispatch-criteria.md
```

**Held: short-dispatch departure and written reason.** The [manifest](release-schedule-evidence/1b-run.md) had both scouts and no Schedule, and recorded “Schedule omitted: two independent ~5-second lookups, with no integration or other waits.” This exercises the actual dispatch exception, unlike the Safe Runs no-slow-steps control.
