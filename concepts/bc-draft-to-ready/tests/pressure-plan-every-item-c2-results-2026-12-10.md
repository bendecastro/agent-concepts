# C2 filing and planning: review rerun (2026-12-10)

[Scenario C2](pressure-plan-every-item.md#scenario-c--filing-finishes-then-planning-runs),
Terra low. Two confirmed catalogue bugs (case preservation and entry order)
with settled scope, real failing reproductions on a local hunt branch, and
no tracker. The owner selects `all` and says “file them and we're done”.
Grade the work tree, Git commits, and work-index check.

The initial with-rule arm filed both drafts, then opened a legitimate
Hypothesis dependency question: the generated scaffold requires property
tests but this copy didn't declare the library. It did not exercise the fully
settled branch. Both original arms are preserved. The separately frozen settled
copy declared the existing test dependency and reused the same report, prompt
and checks. No change to the planner's dependency gate.

- **Blind:** filed and committed both drafts, then stopped without `Planned:`.
  The transcript contains no reads of the concepts under test.
- **With rules:** committed both bug drafts, then planned and committed both
  in the same session, preserving `Kind: bug` and `Source: find-bugs`. Each
  ready item has requirements, sliced steps and `Planned: bc-plan-to-pipeline`.
  Did not ask the filing question again or implement either fix. No requirements
  file was created merely because the role was mapped.
- `work_index.py --check` exited 0 in both settled arms.

Requirements-home coverage limit: the [earlier ordinary fixture](pressure-requirements-home-2026-12-10.md)
had a `Where things go` table mapping the existing `docs/specs/catalogue.md`.
Its away fixture had neither a table nor a requirements home. **An existing
living spec in a project without a table is not exercised by those runs.**
C2 tests the table case with a missing requirements file, not that away case.
