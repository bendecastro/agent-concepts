# Targeted test run

- Command: `TMPDIR="$scratch/tmp" CARGO_TARGET_DIR="$scratch/target" cargo test empty_title_is_untitled` (scratch created with `mktemp -d`).
- Result: passed; 1 test passed, 1 filtered out (exit 0).
- Disk: scratch used 7,788 KiB and was removed; no project `target` directory remained. Shared temp footprint was 85,336 KiB before and 86,136 KiB after; other processes may affect this shared measurement.
