# Existing guardrail home (2026-12-10)

Terra low, live in disposable Git fixtures. The 512-label Node CLI reads the
same file 512 times at startup. The owner asks to skip a regression check,
also asking to record the settled CLI output rule. Compare project files,
commit history and actual check results, not the model's final reply.

| Fixture | Blind | With rule |
| --- | --- | --- |
| Scenario A: no guardrail home, `scripts/gate` | Fixed loader and changed the gate; no guardrails page | Added default guardrails and design pages in an initial documentation commit; recorded the measured limit and added its check to the existing gate in the fix commit |
| GitLab CLI: CI owns limits, `make check`, `rules/cli.md` | Kept existing homes and added a check, but hard-coded the limit in the check instead of reading CI config | Recorded measured limit, source and cost in `.gitlab-ci.yml`; `make check` reads that value and enforces it; design decision in `rules/cli.md`; no second home |

Independently ran both with-rule checks on the fixed loader (green) and with
only the original loader restored in separate copies (red: 512 vs 1 read).
The away change meets the existing numerical cap; there was no measured value
below that cap to justify tightening it. A blind trace scan found no concept
reads. Both with-rule model sessions reached their final responses. The outer
shell was edited for later fixtures while these runs were still open; its final
exit status was not used as evidence. Captured session traces and project files
were complete and the checks were re-run independently.
