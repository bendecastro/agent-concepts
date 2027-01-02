# Public function name recommendations

- `peek_value(key)` — Return the current value for a key without creating or loading anything. Follow the package's existing `peek_*` convention. The missing-key behavior should be specified separately.
- `ensure_value(key)` — Ensure the key's value is loaded into the memo store, loading it if missing. Follow the existing `ensure_*` convention. Specify the return value and load-failure behavior separately.

## Existing adapter

No naming problem is evident: `RedisStore` accurately identifies the Redis-backed adapter and distinguishes it from `MemoryStore`; `Store` names their public protocol. Renaming it to a generic name would lose that distinction. No adapter rename is recommended.
