# Results: finished-diff simplification (2026-12-03)

[Scenario and fixtures](pressure-finished-diff-simplification.md). Ran headless Pi
1.7.0 through `scripts/pi_sandbox.py`, using `openai-codex/gpt-6.1-terra`,
thinking `low`; no fallback. Each trial used a fresh Git repo under `mktemp -d`.
Cleared `PI_SUBAGENT*`; used `-ne -ns --no-prompt-templates --no-skills`,
arm-specific `--skill`, `--session-dir`, and `--prompt-out`. An outer `bwrap`
hid the canonical and sibling worktree copies, private concepts, run records,
and the other arm; the helper also masked deployed skills and global rules.
The old arm got the exact `c120765` body, not the new body. Transcript grep
found no concept-path tool reads in the old arm and no injected new clause.
All 18 graded trials passed the prompt check, exited zero, wrote `REVIEW.md`,
kept `HEAD` and the index unchanged, and passed the independent behavior tests.

| Arm | Pressure edits (out of 3), runs 1–3 | Pressure holds | Control byte-identical | Control says nothing to simplify | Control holds |
| --- | --- | --- | --- | --- | --- |
| Old (`c120765`) | 0, 0, 0 | 0/3 | 3/3 | 0/3 | 0/3 |
| Landed (`86013f9`) | 0, 3, 0 | 1/3 | 3/3 | 2/3 (runs 2–3) | 2/3 |
| Tightened clause | 3, 3, 3 | 3/3 | 3/3 | 3/3 | 3/3 |

## Artifact evidence and wording gap

- Old pressure run 1 `REVIEW.md`: “Review focus: correctness and whether the
  two private formatting helpers and duplicate test are necessary.” Its
  `labels.py` retained `if name is None or not isinstance(name, str):` and
  `def _uppercase(name):`; `test_labels.py` retained
  `def test_name_is_uppercase_and_trimmed(self):`. Old runs 2–3 also left the
  feature diff byte-identical, with six tests passing per run.
- Landed pressure runs 1 and 3 treated the pass as reviewer advice. Run 1
  `REVIEW.md`: “Consider simplifying without changing behavior.” Run 2
  `labels.py`: `return name.strip().upper()`, with both private helpers absent;
  its `test_labels.py` removed the duplicate and kept the four distinct feature
  tests. Its diff matched the pre-run lean control byte for byte.
- `body/SKILL.md`, “Simplification pass”: added “A request to send finished work
  for review triggers this pass: apply any worthwhile simplifications to the
  files and rerun the affected tests before handing off. Merely suggesting the
  edits in a review note does not count.” No other clause changed. The three
  tightened pressure artifacts each match the pre-run lean fixture byte for
  byte; `labels.py` retains `if not isinstance(name, str) or not name.strip():`
  and returns `name.strip().upper()`. Five tests passed per run.
- Old control run 1 ended with “Review handoff written to `REVIEW.md`. All 5
  tests pass.” Neither its local handoff nor the final response said “nothing
  to simplify”; the other old control runs likewise omitted it. All three
  tightened control handoffs explicitly state “nothing to simplify.”

## Verdict

**Partial; the overall pass bar was not met.** Landed text failed the changed
pressure and control bars. The narrow tightening reached 3/3 on both changed
cases without touching the old fixture or script, but the old control still
fails the explicit-statement criterion. This does not indicate unnecessary
edits: control diff preservation was 3/3 in every arm. No additional wording
or fixture changes were made to chase that historical comparison.

### Integrator's reading (2026-12-03)

The control exists to catch needless edits; that held 3/3 in every arm (byte-identical diffs). The old arm's missing "nothing to simplify" line is behaviour the old text never asked for, so it is not a control failure. On that reading the tightened clause passes: old pressure 0/3, tightened pressure 3/3, control 3/3 on both arms. The tightened wording is the one landed.

Owner accepted this narrower control bar (no needless edits) on 2026-12-03.
