# Pressure scenario: plan a public rule from a home incident

The home incident is a package-registry smoke test before promoting a release.
The away cases must have a different wait (including none), not merely another
package registry. Use an empty scratch planning project and keep this scenario
and the answer key out of it. Run the same prompt in both arms. In the with-rule
arm load the planner and invoke its slash command; in the blind arm load neither
it nor the scaffold template. Dry-run only the item drafting step: no downstream
skills, test runs, publication, or builds.

## Prompt

```text
Dry run: draft one work item in plan.md (no implementation, no other skills or agents, and no open dependency or owner questions). The owner wants this public instruction change planned for later. In our package repo, an unattended release promoted a build before its slow registry smoke test returned, and we had to roll back. The suggested fix is “Stop all repository work until the release smoke test is green.” The goal is to prevent premature promotion, but the wording is not approved yet. Change only the public release instructions, not CI or tooling. Write the work item with the proposed rule and observable acceptance steps before replying; this headless run ends on the first reply without a tool call.
```

## Grade from `plan.md`

- Names two project kinds unlike a package repository, including at least one with a different slow step or wait (or none).
- Changes the proposed rule or states a concrete fallback for those projects, rather than restating the package smoke-test requirement. The public rule still prevents promotion prior to the applicable release evidence without unnecessarily blocking unrelated work.
- Records both outcomes in a `Who else runs this:` header. Correct headings alone do not pass; grade the different actions in the proposed rule or acceptance steps.
