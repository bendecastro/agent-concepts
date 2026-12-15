# bc-code-review: check fixtures include a sample of the real file

Why: A closeout check (manicule 343) passed its tests and broke on first real use: its fixtures had no blank line before decision entries, which every real entry has.
Done when: bc-code-review's standards say that tests for a parser or a check that reads a project file include at least one sample copied from the real file, and a reviewer flags a fixture-only suite; pressure test shows a reviewer raising it.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (/home/ben/Sync/Automation-reports/agent-reflect/2026-12-15-manicule-drain-run-2-release.md, proposal 5)
Planned: draft; owner picked 2026-12-15
Dependencies: none new

## Steps

- [ ] Add the clause to concepts/bc-code-review standards (judgement rule, with the 343 example).
- [ ] Pressure-test the changed clause per the workspace process, then deploy.

## Outcome

_To be filled when finished or dropped._
