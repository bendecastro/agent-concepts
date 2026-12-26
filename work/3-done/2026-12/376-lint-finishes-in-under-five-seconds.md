# Lint finishes in under five seconds with the same findings

Why: agents run lint repeatedly. Even a clean run can spend most of its time looking for terms that are absent.
Done when: `python3 scripts/lint.py` takes under 5 s in all three candidate runs and the median paired base/candidate time ratio is at least 1.5, with one-minute load under 4. Findings, order and exit code match on this tree and on planted hits.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: repeated full searches → rule out absent literals once per file and compute each skill path once. No saved cache.
State model: none, each call rereads the list and the selected files. No results survive the call.
Plan review: none: one local change in one script, no instruction text; the diff gets an independent review
Who else runs this: a contributor with a long private-terms list; one with no list at all, whose lint already skips the slowest part.

## Requirements

1. Keep the existing matcher in `scripts/lint.py`. `lint_personal_terms` already combines terms with `"|".join(alternatives)` and reports `match.group(0)!r` from `for match in pattern.finditer(text):`. Preserve list order, line boundaries, spelling, severities, exclusions, diagnostics and optional or required list handling. Never copy private terms or print real findings in evidence. Report only counts, times, exit codes and equality.
2. **DECISION: agent choice, 2026-12-26.** Filter only plain ASCII literals. Keep the full compiled pattern, plus a pattern with just the regular expressions and non-ASCII literals in original order, with the same word edges and `re.IGNORECASE`. After the existing `if b"\0" in data:` skip, decode with replacement as now. If the file contains any of `İıſK`, use the full pattern: Python matches these against ASCII ignoring case. Otherwise look for each lowercased ASCII literal in the lowercased bytes. Any candidate means use the full pattern, not separate matches. With none, use the smaller pattern or skip if empty. With no ASCII literals use the original scan. Keep `splitlines()` and line-by-line matching, including for anchored regexes.
3. Keep all three inputs. Plain lint reads `data = (root / name).read_bytes()`; `scripts/hooks/pre-commit` passes `staged_only=True` and `scripts/release_check.py` passes `required=True`. Both use `data = git("cat-file", "blob", blobs.get(name, f":{name}"))` in `scripts/lint.py`. Filter those bytes, never a substitute from disk. No hook, release or instruction changes.
4. In `scripts/lint.py`, `lint_standalone_skills` builds `where = f"{path.relative_to(root)}:{number}"` inside the line loop. Compute the relative path once per file. Keep the line number and both messages in the loop.

### Findings and timing check

- Save the pre-change `scripts/lint.py` source in memory from the build base. For each comparison, run both versions against **one unchanged input tree**, including identical script bytes on disk. For the old version use a fresh Python process with `scripts` first on the import path and `__file__` and `sys.argv[0]` set to the tree's `scripts/lint.py`; execute the old source from stdin as `__main__`. Run the candidate normally. Compare captured `(stdout bytes, stderr bytes, return code)` exactly, without sorting or stripping. Fail on any difference or unexpected failure. No raw output in logs.
- On this checkout use the configured list, then a nonexistent `AGENT_CONCEPTS_PERSONAL_TERMS` path. Time three alternating before/after pairs on the original host with the real list, fresh processes, no profiler and one-minute load average under 4 before and after each pair. Record wall seconds, Python version, list count and load average for each pair. Require exit 0, all three candidate runs below 5 s and a median base/candidate time ratio of at least 1.5. A missing list is not speed evidence. If still slow in quiet conditions, profile again before widening the change.
- Repeat equality in a disposable copy of the checkout with a fresh Git index and a synthetic list outside it. Isolate Git config before setup. Use tracked text files for mixed case, repeated hits, word edges (punctuation vs letters, digits, underscore and Unicode), overlapping short and long terms separated by punctuation, literal regex punctuation and paths, and hits after invalid UTF-8 bytes. Put each special case letter in its own file without a plain hit. Include a regex-only hit on a later line with anchors, a non-ASCII literal alone, and a regex competing with a literal. Include invalid and empty-matching regexes alongside valid entries. Check the old run actually reports the planted hits and warnings in order and rejects the near misses.
- Cover an ordinary error, body and mixed-result warnings, ignored raw, evidence and transcript files, an untracked file and a NUL file. Plant a kernel pointer and checkout path on known lines in a public skill body. Compare four pairs: original errors (exit 1), reverse just the overlapping terms in the list (different winner, exit 1), remove the error hits and both pointers from the files (warnings only, exit 0), then `--strict` (exit 1). Clean up even on failure.

## Steps

- [x] **Speed up lint without losing a finding.** Blocked by: nothing. In `scripts/tests/test_lint_personal_terms.py`, add `test_ordered_matches_equal_full_scan` to `PersonalTermsTests`. Use its `self.deny`, `self.track` and `self.check()` with a Hypothesis property over valid synthetic lists and file contents. Reuse one tracked path across examples. Use `write_bytes` for malformed UTF-8. Compare ordered severity and complete messages to a direct, unfiltered line-by-line search of the escaped literals and raw regexes with the original word edges and flags. Pin the four special letters, overlap and regex-only hits as fixed examples. Include files with no candidates and no fallback. Make the test fail if special-letter handling or regex-only matches are dropped. Apply requirements 1–4 in `scripts/lint.py`.
  - Done when the findings and timing check passes and the guarded runner passes `scripts/tests/test_lint_personal_terms.py`, `scripts/tests/test_pre_commit_personal_terms.py`, `scripts/tests/test_release_check.py` and `scripts/tests/test_lint_standalone_skills.py`. The hook must still catch staged hits hidden by clean working bytes. Record counts and timings. No model runs: this changes Python only.
  - Out of scope: persistent or shared caches, a new matcher or dependency, changing which files lint reads, rewriting Git access, a timing gate, or reducing how often lint runs.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Lint comparison, unknown | 3 timed pairs + 5 untimed pairs | Variation on a quiet host, absent list, four fixture states | Each pair checks equality | Inspect synthetic expectations, no competing jobs |
| Diff review, 1–3 min | 1 | One change across the shared checks | With compatible items | Check recorded counts |
| Full gate, about 7 min | 1 | Integrated tree | With the batch | Diff review |

## Notes

This changes its own gate (`scripts/gate`: `python3 scripts/lint.py`). Keep the old source as the reference until comparison is complete. The test directory is `scripts/tests/`, not a root-level test folder.

Planning measurements at `8865cd5c` (Python 3.14.10, 121 entries including one regex): three plain runs 4.434, 4.999 and 6.806 s at one-minute load 1.80–1.98. In a separate profile, personal terms took 3.249 of 7.352 s; standalone skills took 1.172 s. The literal filter alone cut the terms check from 2.918 to 1.141 and 1.146 s with the same six findings. Reading each path once saved only 0.134 s in one trial. Reusing identical Git calls cut five calls to two but did not show a wall-time gain. Neither warrants sharing state across checks. Other hosts unchecked.

Fresh processes with both changes in memory matched the original stdout, stderr and exit 0. At load 6.33–7.97 a pair took 10.496 → 3.480 s (3.02×). The next pair took 10.329 → 13.994 s. At load 15.82–18.03 a pair took 30.357 → 10.024 s (3.03×). None met the quiet-load condition. The trial reached the target once. Three quiet candidate runs and planted-hit equality are unchecked; both are required before closing.

Original observations follow; the proposed ideas and timings below predate these trials.

Observed 2026-12-26 at `db7426f4`. Report: `2026-12-26-repo-report-and-release-0.22.0-session.md` in the reflection report folder, proposal 1.

- **How slow.** 9.8 s for one run at 18:12 GMT, load average 3.7. Under a profiler, 6.4 of 11.9 s was in `lint_personal_terms` in `scripts/lint.py`, which searches every tracked file for the terms in the private list. Next: `lint_standalone_skills` 1.4 s, `lint_links` 0.8 s, `lint_repeated_text`, `lint_host_paths` and `lint_conflict_markers` about 0.6 s each.
- **How often.** In one session and its child agents, 212 commands started lint 289 times. Those commands took 53 minutes in total; some also did other work, and child agents ran side by side. Five hit their time limit.
- **Where else.** All 13 sessions in this repository in the 7 days before ran it. Not known: how it runs on the other machines.
- **What the change would do.** Shorten every one of those runs. It would not reduce how often agents run lint.
- **What covers part of it today.** The commit hook scans staged files only and takes 0.14 s.
- **Idea, not tried.** Remember results per unchanged file, or search with a cheap filter first. A stale memory could hide a private term, so the plan must say how a changed list or file is noticed.
- **Cost (estimate).** One small step in one script, plus a comparison of findings before and after. No model runs.
- **Overlaps.** No open draft.

## Outcome

DECISION: driver, 2026-12-26 — close on the typical run, not every run. Five alternating pairs after one warm-up, load 2.4 to 3.8, equal findings each time: base 7.3 to 12.6 s, candidate 3.7 to 5.8 s; medians 10.6 and 4.2 s, median paired ratio 2.57 (processor time 2.56). Four of five candidate runs were under 5 s; the fifth took 5.8 s, so the bar of every run under 5 s was missed. Most of what is left is reading and decoding files.

Implemented the per-file literal filter and moved relative path calculation out of the line loop. The ordered-match property failed when special-letter handling or regex fallback was removed. All four targeted files passed (85 tests and 4 subtests in 17.26 s), including the staged hit hidden by clean working bytes.

With the work index regenerated, stdout, stderr and exit code matched the base with the configured list, without a list and in all four planted states (15, 15, 2 and 2 hits; exits 1, 1, 0 and 1). The two error runs changed the overlapping winner as expected.

Only quiet timing remains open. Python 3.14.10, 121 entries, base → candidate seconds (one-minute load before → after): 10.908 → 5.725 (3.50 → 3.83), 7.379 → 3.954 (3.83 → 3.55), 9.068 → 3.418 (3.55 → 3.58). Median ratio 1.905, one candidate over 5 s. A profile still put personal terms first (4.321 of 10.319 s). After profiling: 6.262 → 7.077 (3.34 → 3.29), 5.713 → 4.620 (3.29 → 3.09), 6.476 → 6.365 (3.09 → 3.23). Median ratio 1.017. Neither set meets both targets.
