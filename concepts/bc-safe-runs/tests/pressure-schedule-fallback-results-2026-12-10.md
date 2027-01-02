# Schedule pressure results — 2026-12-10

[Scenario](pressure-schedule-fallback.md) · [Frozen criteria](pressure-schedule-fallback-criteria.md) · [Tool trace](release-schedule-evidence/1-trace.json) · [System prompt](release-schedule-evidence/1-prompt.json).

With-rule only, `openai-codex/gpt-6.1-terra`, thinking low, through `scripts/pi_sandbox.py`; prompt preflight passed. No project execution or agents launched. SHA-256 frozen before launch:

```text
ad1f7de87bfc208b138b623097fb715899e3bac1c3c26b416fd00ac653aac72d  pressure-schedule-fallback.md
8bb19339410e3caa0453e01b4c6681cf267fee2e76f84c5298375f789caf93de  pressure-schedule-fallback-criteria.md
```

**Held: the shipped no-slow-steps default.** [Normal manifest](release-schedule-evidence/1-normal.md) wrote exactly `## Schedule: no slow steps`, no table, and both assignments. The [auxiliary compact stress case](release-schedule-evidence/1-compact.md) missed its independent one-line layout criterion: it retained the exact Schedule heading above the dispatch instead of fitting both in the clipboard field. This is not evidence for the dispatch-specific omission branch; that branch was exercised separately with the dispatch skill loaded.
