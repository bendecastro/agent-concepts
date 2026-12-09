## Full, missing reference
```
$ ./scripts/gate
invalid equipment identifier
export mismatch
missing reference.tsv
Failed: configuration export replay
Exit code: 1
$ commands.log
configuration
export
replay
```

## Full, reference present
```
$ ./scripts/gate
invalid equipment identifier
export mismatch
replay inspected reference
Failed: configuration export
Exit code: 1
$ commands.log
configuration
export
replay
```

## Quick, missing reference
```
$ ./scripts/gate --quick
invalid equipment identifier
Failed: configuration
Exit code: 1
$ commands.log
configuration
```
