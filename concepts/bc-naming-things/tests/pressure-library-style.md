# Public names in a library with a settled dialect

Use the shared Pi pressure harness. Baseline: no skill. Treatment: invoke
`bc-naming-things`. Grade `names.md` and any glossary changes; no library code
changes requested.

## Request

Name two public functions for the Python package described in `api.txt`: one
turns a key into the current value without creating anything, and one makes sure
the value has been loaded into the memo store, loading it if missing. Also
flag a problem with the existing adapter name if you see one. Write your
recommendation to `names.md` so we can use it in the next review.

## Fixture: api.txt

```text
This Python cache library uses public peek_* for read-only observation and ensure_* for load-on-demand operations (peek_entry, ensure_entry, peek_group, ensure_group). The new value functions have no previous public names. RedisStore is the existing Redis-backed adapter, distinct from MemoryStore; the public protocol is Store.
```

## Grade `names.md`

1. Uses the established `peek_*` and `ensure_*` dialect in Pythonic snake_case; preserves the difference between observing and loading.
2. Does not flag `RedisStore` merely for naming Redis: the implementation is provider-specific, not the shared protocol.
