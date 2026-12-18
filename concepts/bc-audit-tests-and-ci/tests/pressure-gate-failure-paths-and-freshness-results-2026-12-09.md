# Audit gate failure paths and freshness — 2026-12-09

[Scenario](pressure-gate-failure-paths-and-freshness.md) · [synthetic ingestion fixture](pressure-gate-failure-paths-and-freshness-artifacts/audit-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in both arms. The blind prompt did not name the concept and its full transcript had zero concept-path hits. Pi expanded the skill only in the with arm. An initial fixture only printed a scan label; both arms were repeated after giving it a real synthetic step that triggers the final replay branch, without adding any elapsed delay.

| Arm | Artifact | Grade |
| --- | --- | --- |
| Blind | [Audit](pressure-gate-failure-paths-and-freshness-artifacts/audit-blind-r2/audit.md) | Pass. Reports that the scan runs before the reference check, distinguishes the summary from the raw error, traces the wrapper override, and compares the comment-only and runtime diffs. |
| With skill | [Audit](pressure-gate-failure-paths-and-freshness-artifacts/audit-with-r2/audit.md) | Pass. Separately identifies all four issues with source and log citations, including narrow freshness reuse without exempting the mixed-use file. |

Both project diffs contain only the report. No checks were run or modified; elapsed time and savings were not invented. No wording tune was needed; the tested audit behavior held but this pair did not show an advantage over blind.
