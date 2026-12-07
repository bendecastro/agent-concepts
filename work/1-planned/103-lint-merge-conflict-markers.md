# Catch committed merge-conflict markers in lint

Why: a previous integration merge (`064`) committed `<<<<<<<`/`>>>>>>>` lines into `.bc-agent/log.md` and `CHANGELOG.md` and the full gate still passed because `scripts/lint.py` only checks `.sync-conflict-` filenames, not conflict markers inside tracked files.
Done when: `scripts/lint.py` fails on committed merge-conflict marker lines (`<<<<<<<`, `=======`, `>>>>>>>`) in tracked files (exempting immutable test/research fixtures that intentionally contain examples if needed) and unit tests cover both positive detection and clean files.
Stage: next
Blocked by: nothing
Kind: bug
Source: 064 integration 2026-11-28

## Steps

- [ ] Inspect existing tracked files and test fixtures for intentional conflict-marker strings, define exact marker rules (start-of-line `<<<<<<< `, `=======`, `>>>>>>> ` with exemption scope), and add unit tests in `scripts/tests/`.
- [ ] Implement the conflict-marker check in `scripts/lint.py` and verify existing tests and `scripts/lint.py` pass.

## Outcome

Pending.
