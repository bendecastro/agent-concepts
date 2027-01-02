# Recommended names

- `peek_value(key)`: return the current value for a key without creating or loading anything.
- `ensure_value(key)`: ensure the value is loaded into the memo store, loading it if missing, and return it.

`RedisStore` is a clear name for the existing Redis-backed adapter: it distinguishes it from `MemoryStore` and is consistent with the `Store` protocol. No rename is needed.
