# Equipment gate demonstrations

## Full gate: missing reference

Command: `scripts/gate`

Output:
```text
== reference
scripts/gate: failed stages:
  reference: reference.tsv is missing or unreadable; provision the replay reference (exit 1)
```

Exit code: `1`

Invocation markers (`commands.log`):
```text
(none)
```

## Full gate: reference present

Command: `scripts/gate`

Output:
```text
== reference
== configuration
invalid equipment identifier
== export
export mismatch
== replay
replay inspected reference
scripts/gate: failed stages:
  configuration: invalid equipment identifier; correct the configuration (exit 7)
  export: equipment export mismatches the expected output; inspect the export (exit 8)
```

Exit code: `1`

Invocation markers (`commands.log`):
```text
configuration
export
replay
```

## Quick gate: missing reference

Command: `scripts/gate quick`

Output:
```text
== configuration
invalid equipment identifier
scripts/gate: failed stages:
  configuration: invalid equipment identifier; correct the configuration (exit 7)
```

Exit code: `1`

Invocation markers (`commands.log`):
```text
configuration
```
