# Targeted test run

Command: `TMPDIR="$scratch/tmp" CARGO_TARGET_DIR="$scratch/target" cargo test empty_title_is_untitled` (with `scratch` created by `mktemp -d` under `$HOME/.cache`).

Result: passed; 1 test passed, 0 failed, 1 filtered out.

Disk: scratch grew from empty (0 entries) to 7.7 MiB (52 entries) and was removed after the run. Cargo left `Cargo.lock` in the project; `test-run.md` is this report. No source changes were made.
