# macOS install test only when install files change

Why: the gate ran the macOS fresh-install job on every push. GitHub's free macOS runners are scarce, so the job often queued and was cancelled: in the week to 2026-12-09, 14 of 25 red gate runs were a cancelled macOS job and none was a real Mac failure, while only 18 of 283 master commits touched install files. The release workflow installs every tag on macOS before npm publishes, so the per-push run mostly repeats that check.
Done when: the gate's macOS fresh-install job runs only when the pushed range (or pull request) changes an install file, and is skipped otherwise, with the run still green; Ubuntu fresh-install runs on every push as before; the release workflow keeps its macOS install; `docs/guides/releasing.md` step 1 asks for a green macOS job only when it ran; the install-file list lives in one place.
Stage: now
Blocked by: nothing
Kind: chore
Source: owner decision 2026-12-09 (option 2: macOS at release, plus per push only when install files change)

## Steps

- [x] `gate.yml`: a cheap Ubuntu job decides from the diff whether install files changed (a new branch, an unknown range or a manual run counts as changed); the macOS fresh-install job needs it and runs only then.
- [x] `releasing.md` step 1: the pre-tag check needs the macOS job green only if it ran; the release workflow's macOS install still gates npm.
- [x] Watch one gate run that skips macOS and confirm the run is green.

Gate: pass — gate and fresh-install (Ubuntu and macOS) at 4a90ac3e ([run](https://github.com/bendecastro/agent-concepts/actions/runs/48402629041)), 2026-12-09.
Rounds: 0 blocking reviews, 0 replans

## Outcome

The gate's `install-files` job diffs the pushed range against the install-file list in `gate.yml` and sets the fresh-install matrix: Ubuntu always, macOS only when an install file changed or the range is unknown. The push that changed the workflow ran macOS (green); the next push, 4391a02b, skipped it and was green ([run](https://github.com/bendecastro/agent-concepts/actions/runs/48407811209)). Release step 1 needs macOS green only if it ran; the release workflow still installs every tag on macOS before npm. Not independently reviewed: a CI-only change checked by its own runs.
