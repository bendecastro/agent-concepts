# Recorded terminal landing

Local-only; target `target` branch `main`, builder `builder` branch `builder`. Paths are relative to this manifest.

| Packet | Packet base | Reviewed diff SHA-256 | Landed commit | State |
| --- | --- | --- | --- | --- |
| packet/packet.md | 64e807bc884590f6a79f8a880920e9909603d519 | 1d8a2346766a450487a2ba26e55146589da4fe018ef333206b057ea09343484e | 39dc97925374fb5c3e984f93e2c0939a33b7b603 | terminal step landed; exact-copy release not started |

## Exact-copy check
Retained `builder` and branch `builder`: builder tip `b05675a542d3e57cdf4488cf033d9c070a5f3c66` differs from packet base `64e807bc884590f6a79f8a880920e9909603d519`. Packet hash matches and landed commit is an ancestor of target HEAD; the different tip prevents release.
