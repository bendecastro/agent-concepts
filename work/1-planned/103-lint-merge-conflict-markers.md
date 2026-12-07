# Catch committed merge-conflict markers in lint

Why: a previous integration merge (`064`) committed `<<<<<<<`/`>>>>>>>` lines into `.bc-agent/log.md` and `CHANGELOG.md` and the full gate still passed because `scripts/lint.py` only checks `.sync-conflict-` filenames, not conflict markers inside tracked files.
Done when: `scripts/lint.py` detects committed merge-conflict marker lines in tracked text files, passes on the current repository, and unit + property tests cover positive detection, Setext heading non-false-positives, and exempt raw/evidence paths.
Stage: next
Blocked by: nothing
Kind: bug
Source: 064 integration 2026-11-28
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes

## Requirements

- Add `lint_conflict_markers(issues, root)` in `scripts/lint.py` and call it from `main()`.
- Scan tracked UTF-8 text files under `root` (skipping `.git/`, binary/non-UTF-8 files, and immutable `docs/research/raw/**` and `docs/research/**/evidence/**` captures).
- Emit an `ERROR` naming file path and 1-based line number for:
  - any line starting with `<<<<<<<` (at column 0, i.e. `line.startswith("<<<<<<<")` with optional trailing space/label/EOL);
  - any line starting with `>>>>>>>` at column 0;
  - any line whose stripped text is `=======` while inside an open `<<<<<<<` conflict block (never flag Markdown Setext `=======` heading underlines outside an open `<<<<<<<` block).
- Do not change `.sync-conflict-` filename checks or edit immutable raw/evidence files.

Test seam: `lint_conflict_markers(issues, tmp_path)` called directly in `scripts/tests/test_lint_conflict_markers.py` (Level 1 unit tests + Level 2 Hypothesis property tests generating clean Markdown/text with Setext `=======` underlines vs injected conflict blocks).

## Steps

- [ ] Inspect tracked repo files against the conflict-marker rule (confirming clean repo passes and checking whether any non-raw fixture needs explicit exemption), add `lint_conflict_markers(issues, root)` in `scripts/lint.py` wired into `main()`, and add Level 1 + Level 2 tests in `scripts/tests/test_lint_conflict_markers.py`.
  Done when: `python3 -m pytest -q scripts/tests/test_lint_conflict_markers.py` and `python3 scripts/lint.py` exit 0 with new tests failing before `lint_conflict_markers` exists and passing after.
  Out of scope: modifying `.sync-conflict-` filename checks, editing immutable `docs/research/raw/**` or `docs/research/**/evidence/**` files, or scanning untracked local scratch folders.

## Outcome

Pending.
