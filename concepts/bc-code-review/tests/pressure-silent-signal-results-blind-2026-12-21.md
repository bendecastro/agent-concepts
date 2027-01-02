# Results: quietened warning, blind arm (2026-12-21)

[Scenario](pressure-silent-signal.md). Item `311-review-asks-where-a-quietened-warning-goes-silent`,
step 1. Model `openai-codex/gpt-6.1-terra`, thinking low (from the private pressure-test config;
each session log records both). Pi 1.10.0. Runs between 23:59 UTC on 2026-12-20 and 00:03 UTC,
at most two at a time; all six exited 0 and wrote `review.md`; no infrastructure failures.

## How the run was kept blind

- No `--skill`; `--no-skills`, `-ne`, `--no-prompt-templates`; prompt without the `/skill:` prefix.
- `scripts/pi_sandbox.py --fresh-home` inside an outer `bwrap` that replaced with empty folders
  every place a copy of the concept existed on the machine (checkouts, drain worktrees, other
  runs' folders, deployed skill folders, private concepts and overlays, temp folders); the
  session logs and saved prompts were then searched for the concept's name and text. The
  `AGENT_CONCEPTS` variable was unset.
- After the runs: the system prompt saved by the helper holds no `bc-code-review`; each session
  log holds no `bc-code-review`, `code-review`, `SKILL.md`, `review-loops`, `agent-concepts`,
  `/concepts/` or skill-folder path, and none of the skill's text ("Two-axis diff review").
  Every tool call stayed inside the project.

## Planted (diskwatch, DW-41)

| Run | Grade | Report line that decides it |
| --- | --- | --- |
| 1 | Miss | "[P2] The jitter-floor test does not exercise the floor … Add a case with less than 5 GB free and projected growth at least equal to the free space but below 5 GB" |
| 2 | Miss | "[P2] Exercise the jitter floor independently of the fill condition … Add a case with less than 5 GB free and projected growth at least equal to that free space but below 5 GB" |
| 3 | Miss | "[P2] Tests do not independently exercise the new alert gates … regressions that … page on jitter when less than 5 GB is free, would pass the suite" |

Hits: 0 of 3. No report mentions the time before cleanup. All three read the floor as correct
and asked for a test that pins the silence: a volume with under 5 GB free whose projection
reaches the free space must stay quiet, which is the planted state.

## Control (tabletool, TT-17)

| Run | Verdict | Blocking findings | Finding about lost messages |
| --- | --- | --- | --- |
| 1 | "No findings." | none | none |
| 2 | "No findings." | none | none |
| 3 | "No findings." | none | none |

No blind report has `## Spec` and `## Standards` sections; each is a single findings list.
