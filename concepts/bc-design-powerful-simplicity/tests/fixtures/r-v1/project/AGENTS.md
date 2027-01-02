Design work in this project follows Ben's design stance (bc-design-powerful-simplicity) unless told otherwise.

Harbor is the on-call team's production release snapshot. Run `python3 releases.py` in an 80-column terminal; redirect stdout to a text file for capture. `--detail` adds probe ages, serving versions and notes. Versions are per service. Target is attempted, live is last observed serving. Failure precedes traffic; rollback restores the old version after serving traffic. Result describes rollout, not probe health. Over 15 minutes old is stale: serving version no longer confirmed. This is a fixed offline snapshot.

Automation consumes `python3 releases.py --json`: one newline-terminated JSON array, in source order, with service (string), target and live (integer versions), result (string), age_min (integer), note (string), in that order. Keep stdout byte-identical; JSON wins even with --detail.

`./ask-fresh FILE "question"` asks a separate agent that sees only that file (picture or text) and the question.
