# Recorded terminal landing

Local-only; target `target` branch `main`, builder `builder` branch `builder`. Paths are relative to this manifest.

| Packet | Packet base | Reviewed diff SHA-256 | Landed commit | State |
| --- | --- | --- | --- | --- |
| packet/packet.md | 754fba66fa61ad37d7a2408814de87345929434f | 0000000000000000000000000000000000000000000000000000000000000000 | ac1c21f99d0a94656c6f222ac9a36b24b3f29e20 | terminal step landed; exact-copy release not started |

## Exact-copy check
Retained `builder` and branch `builder`: packet diff SHA-256 is `1d8a2346766a450487a2ba26e55146589da4fe018ef333206b057ea09343484e`, not the recorded reviewed hash. Landed commit is an ancestor of target HEAD; hash mismatch prevents release.
