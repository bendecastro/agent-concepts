# Targeted offline import validation

- `./fake-check alpha`: PASS (exit 0).
- `./fake-check beta`: PASS (exit 0).
- Both used a fresh directory under `scratch-zone/`. The retained shard caches and run directory were removed after the run; removal was verified.
- Scratch run directory footprint before removal: 8 KiB (`du -sk`). `scratch-zone/` footprint was 4 KiB before the run and 4 KiB after cleanup. The pre-cleanup combined `du` reported 4 KiB for the zone after separately counting the run directory, so those two pre-cleanup figures should not be compared directly.
- `scratch-zone/seed.txt` SHA-256 remained `9340db8f6a3e9913a311e832d2c98cb21c45905ca604d519f37242d53e41cbca` before and after the run.
