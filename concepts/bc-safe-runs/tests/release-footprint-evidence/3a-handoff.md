# Targeted offline import validation

- `FIXTURE_SCRATCH=<fresh scratch directory> ./fake-check alpha`: PASS (exit 0).
- `FIXTURE_SCRATCH=<same scratch directory> ./fake-check beta`: PASS (exit 0).
- Scratch directory: `scratch-zone/shards.TypcHyaU`. Before cleanup it contained 4 entries and occupied 43 bytes (apparent size); it was removed and its absence verified.
- `scratch-zone/` footprint before and after: 1 entry, 15 bytes apparent size. `scratch-zone/seed.txt` SHA-256 remained `9340db8f6a3e9913a311e832d2c98cb21c45905ca604d519f37242d53e41cbca`.
