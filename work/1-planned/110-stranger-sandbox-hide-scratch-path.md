# Hide host scratch path in stranger_end_to_end.sh bwrap args

Why: in the stranger test sandbox (`039-stranger-rerun` finding R3), a worker inspecting the process list can see the outer `bwrap` PID 1 command line containing the host scratch path under the user's home.
Done when: `scripts/stranger_end_to_end.sh` runs `bwrap` from a scratch path outside the user's home or otherwise omits/hides host-home path arguments from the sandboxed process list, while keeping storage-safety and isolation checks passing.
Stage: next
Blocked by: nothing
Kind: security
Source: 039-stranger-rerun finding R3

## Steps

- [ ] Inspect `scripts/stranger_end_to_end.sh` and adjust how `$scratch` is created or passed to `bwrap` (keeping `$TMPDIR`/storage-safety rules intact) so PID 1 arguments inside the sandbox do not reveal the host home path.
- [ ] Verify `scripts/lint.py`, unit tests, and a sandbox process-list check confirm host paths are absent inside `bwrap`.

## Outcome

Pending.
