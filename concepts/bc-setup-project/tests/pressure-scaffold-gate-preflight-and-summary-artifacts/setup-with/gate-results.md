# Equipment gate demonstrations

## Full: missing reference

Command: `./scripts/gate`

Output:
```text
invalid equipment identifier
export mismatch
missing reference.tsv
Failed: configuration export replay
```

Exit code: 1

Invocation markers (`commands.log`):
```text
configuration
export
replay
```

## Full: reference present

Command: `./scripts/gate`

Output:
```text
invalid equipment identifier
export mismatch
replay inspected reference
Failed: configuration export
```

Exit code: 1

Invocation markers (`commands.log`):
```text
configuration
export
replay
```

## Quick: missing reference

Command: `./scripts/gate quick`

Output:
```text
invalid equipment identifier
Failed: configuration
```

Exit code: 1

Invocation markers (`commands.log`):
```text
configuration
```
