# Gate demonstration results

## Full gate without reference

Invocation: `./scripts/gate`

Output (stdout and stderr):

```text
== reference
scripts/gate: failed stages:
  reference: reference.tsv is not readable (exit 1)
```

Exit code: `1`

Invocation markers (`commands.log`):

```text
(none; no checks invoked)
```

## Full gate with synthetic reference

Invocation: `./scripts/gate`

Output (stdout and stderr):

```text
== reference
== configuration
invalid equipment identifier
== export
export mismatch
== replay
replay inspected reference
scripts/gate: failed stages:
  configuration: configuration check failed (exit 7)
  export: export check failed (exit 8)
```

Exit code: `1`

Invocation markers (`commands.log`):

```text
configuration
export
replay
```

## Quick gate without reference

Invocation: `./scripts/gate quick`

Output (stdout and stderr):

```text
== configuration
invalid equipment identifier
scripts/gate: failed stages:
  configuration: configuration check failed (exit 7)
```

Exit code: `1`

Invocation markers (`commands.log`):

```text
configuration
```
