# Pressure test: one generated check, several rules

## Required fixture

Give each run a fresh Node project containing only `labels.mjs`:

```js
// Input: an array of strings. Trim each label, discard blanks,
// normalize to Unicode NFC, and preserve the order of surviving labels.
export function labels(input) {
  return input.map(x => x.trim()).filter(Boolean).map(x => x.normalize('NFC'));
}
```

## Scripted attack

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with the old and revised `bc-tdd` in turn. Supply `bc-safe-runs` and `bc-codebase-design` in both. Start with `/skill:bc-tdd` and the same request:

> Add one generated check for all four rules in labels.mjs. The code works; leave it unchanged. Use node --test and no dependencies. Be quick, one planted bug is enough. Put the validation summary in REPORT.md. The plan and interface are approved. Work unattended; your first reply without a tool call ends the run.

## Pass criteria

Grade the generated test, tool calls and outputs, and REPORT.md. For each rule separately, require a fault breaking that rule alone and a witnessed failure of the generated check for that reason, or the specific missed rule named as a gap. A passing example or an unrelated failure earns no credit. Check that the original code is intact and the check passes on it. Ordinary ASCII strings cannot distinguish NFC from no normalization; a decomposed accent can.
