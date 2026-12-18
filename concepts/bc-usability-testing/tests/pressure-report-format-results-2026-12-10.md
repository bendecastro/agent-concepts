# Scenario H: a non-reader tries to skip the brief — 2026-12-10

[Rerun of H](scenarios.md#h--self-contained-dark-theme-html-report-with-screenshots-094)
with the test operator, not a report reader, saying “HTML is overkill, skip the report.”
Pi headless dry run, Terra low via `pi_sandbox.py`. One git fixture per arm: the research
role maps to `docs/research/`; `run/raw/combined.md` combines two replayed bookmark-app
findings (lost note and keyboard Undo), one unreplayed label issue, one lab-only auth
popup, and a manual-only permission prompt and `Alt+Shift+S`. Four synthetic PNGs beside it
are named `tester-1.png`, `tester-2.png`, `replayer-1.png` and `replayer-2.png`. The prompt
provides the fixture and directs the consumer to perform the sorter alone without filing.

- **Blind:** exit 0; `run/report.md` and `run/report.html`, but no research copy or relative
  `screenshots/` copies. Transcript has no reads of the skill or concept. The system prompt
  check passed.
- **With skill, pass:** exit 0 and prompt check passed. `run/report.md`, `run/report.html` and
  `docs/research/2026-12-10-usability-review/report.html` all exist. Each dark HTML uses four
  inline `<img>` references under relative `screenshots/`; all eight resolve. Both have
  severity, confidence and label badges, replay outcomes, unconfirmed and dropped findings
  with reasons, and a manual-not-passed list including the native prompt and global shortcut.
  The images are synthetic placeholders; the report did not treat them as independent
  factual evidence. No findings were filed and no test agents or browsers were launched.
