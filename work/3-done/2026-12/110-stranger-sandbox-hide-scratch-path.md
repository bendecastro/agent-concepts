# Hide host scratch path in stranger_end_to_end.sh bwrap args

Why: in the stranger test sandbox (`039-stranger-rerun` finding R3), a worker inspecting the process list can see the outer `bwrap` PID 1 command line containing the host scratch path under the user's home.
Done when: `scripts/stranger_end_to_end.sh` passes host-path `bwrap` arguments (`--bind "$scratch" /box`) over a file descriptor via `--args FD` so `/proc/1/cmdline` inside the sandbox reveals no host `$HOME` or `$scratch` path, verified by automated tests in `scripts/tests/` and `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: security
Source: 039-stranger-rerun finding R3
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: OK with notes (independent reviewer, 0 blocking); optional notes left open: skip probe for hosts where bwrap is installed but user namespaces are blocked, an empty process-substitution pipe fd may reach the sandboxed command (no host path).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (808 passed, 5 skipped) on tree c8a3ca75, 2026-12-07.
Rounds: 0 blocking reviews

## Requirements

- Update `box()` in `scripts/stranger_end_to_end.sh` to pass host-path arguments (`--bind "$scratch" /box` and any host bind options) to `bwrap` via `--args <fd>` (NUL-separated arguments fed from a dedicated file descriptor / pipe) instead of directly on `bwrap`'s command line, keeping `scratch=$(mktemp -d)` respecting `$TMPDIR` (never hardcoding `/tmp/`).
- Extend the initial sandbox isolation check in `scripts/stranger_end_to_end.sh` to assert that `/proc/1/cmdline` (and readable `/proc/*/cmdline` entries inside `--unshare-pid`) contain neither `$HOME` nor the host `$scratch` path.

Test seam: an automated test under `scripts/tests/` (`test_stranger_sandbox.py`, Level 1; skipped cleanly when `bwrap` is unavailable or on non-Linux) invoking the `bwrap --args` pattern or `box` helper in a scratch directory inside `$HOME` (or a mock `$HOME` dir) and asserting `/box` is mounted writable while `/proc/1/cmdline` and `/proc/*/cmdline` do not contain `$HOME` or the scratch path.

## Steps

- [x] Update `box()` and the isolation check in `scripts/stranger_end_to_end.sh` to pass host-path bind arguments via `bwrap --args FD` (NUL-delimited) and verify `/proc/1/cmdline` contains neither `$HOME` nor `$scratch`.
  Done when: `box()` uses `--args FD`, `bash -n scripts/stranger_end_to_end.sh` succeeds, and the live `bwrap` isolation snippet passes.
  Out of scope: modifying `scripts/stranger_fixture.py`, `scripts/stranger_rpc_driver.py`, or running a full 30-minute npm soak test.
- [x] Add automated verification under `scripts/tests/` checking `bwrap --args` mount behavior and `/proc/*/cmdline` omission of `$HOME`/`$scratch`, and run `pytest` plus `scripts/lint.py`.
  Blocked by: Update `box()` and the isolation check in `scripts/stranger_end_to_end.sh` to pass host-path bind arguments via `bwrap --args FD` (NUL-delimited) and verify `/proc/1/cmdline` contains neither `$HOME` nor `$scratch`.
  Done when: the new sandbox `pytest` test file and `python3 scripts/lint.py` exit 0 with zero temp-dir leaks.
  Out of scope: changing how `stranger_end_to_end.sh` handles npm vs pack vs checkout install modes.

## Outcome

`box()` in `scripts/stranger_end_to_end.sh` now passes `--bind "$scratch" /box` to `bwrap` through `--args 3` (NUL-separated, fed from process substitution), and a new isolation check fails the run if any `/proc/*/cmdline` inside the sandbox shows `$HOME` or `$scratch`. `scripts/tests/test_stranger_sandbox.py` (2 tests, skipped without `bwrap` or off Linux) failed before the change and passes after. The full 30-minute stranger run was not executed.
