# Reading check: the wiki runner works from the installed skill — 2026-12-25

Changed since 0.20.0: paths only. The runner guide and service templates use the installed skill folder instead of a checkout, and the skill names its retrieval results by file name instead of by link. No rule changed.

The body was copied to `.agents/skills/bc-wiki-maintain` in an empty home, with `AGENT_CONCEPTS` unset:

- **Lint runner.** `run-lint.sh` started from there and reached its detector, which rejected the empty test vault, as it should. Correct.
- **Service template.** `systemd-analyze --user verify` accepted `bc-wiki-lint.service` without a message. Its `ExecStart` script is executable in the copied folder. Correct.
- **Another install location.** The guide says to edit `ExecStart=` in each copied service, including the notifier. Correct.
- **Results files.** `retrieval-results.md` and `retrieval-results-round2.md` are in this folder, where the skill says they are. Correct.

The promotion runner was read, not run, because it writes to a vault. Result: pass. This is a reading check and two command runs, not a model run.
