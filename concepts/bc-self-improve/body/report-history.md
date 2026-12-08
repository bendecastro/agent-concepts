# Open report first

The report directory is `$BC_AGENT_REFLECT_REPORT_DIR` if set, else the parent directory of `--report` if given, else `${XDG_STATE_HOME:-~/.local/state}/bc-agent-reflect/`. Match filenames against `^\d{4}-\d{2}-\d{2}(-[^/]+)?\.md$`. The **latest report** is the one with the greatest date prefix, newest modification time on a tie, excluding this run's own `--report` target. A report is **decided** once it has a line starting `## Decisions`; its open proposals are the lines starting with a number, a dot and a space (`1. `) between `## Proposals` and the next `## ` heading. For each `## Still undecided from <date>` section, check its original report at the recorded path; its items remain open only while that original report is undecided.

Why: an unanswered report is lost work; a new review on top of it buries it.
