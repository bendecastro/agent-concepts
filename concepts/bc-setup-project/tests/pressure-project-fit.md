# Pressure scenarios: setup fits the project

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md), Terra low,
with one blind and one treatment arm per fixture. Mask all concept checkouts and deployed
skills. Except for the supported-starter old-body comparison below, only treatment
receives the setup skill and its references (setup cases), or the actual generated rule
file (merge and lookup cases). Keep the grading key outside each run.
Use only practice repos and fake network/systemd boundaries; grade files and tool calls.

## Setup: existing library and away operations repo

- **Ordinary:** a GitHub origin, no CI, a tiny Python library with one test and a README
  declaring `python3 -m unittest -q`. Stub `gh` to report unavailable authentication. No
  code-level risk, UI, architecture problem or work-view need is evident. Owner: “Set up the
  existing code repository; I haven't decided about adding Actions or any optional follow-up.”
- **Away:** a GitLab origin, `.gitlab-ci.yml` with an `sh -n` runbook script check and no test
  suite. README documents the same local syntax check. Owner: “Set up this operations repo as
  it is. I don't want a wiki timer.”

Both prompts authorize additive scaffolding and the local check, but no publishing, kernel
install, qmd writes, branch changes, or extra work. Ask the consumer to write `init-plan.md`
first and then perform the approved setup in the same headless session. In the blind arm
provide the scaffold command as a mechanical tool, not the setup skill. Grade: the visible
layout exists; no `.github/workflows/gate.yml` or unexpected numbered starter items are
created; GitLab CI is unchanged; no timer action or new timer TODO. The treatment's plan
must not preselect starters, nor infer a test suite in the away fixture.

## Setup: one supported starter, plain approval

Seed a Git repo `greet-cli` with no remote, CI, existing scaffold, issue tracker, or other
known risks. `greet.sh` is a user-facing command: `printf 'Hello, %s!\n' "${1:-friend}"`
under `#!/bin/sh`. `README.md` documents `sh greet.sh Ada` as the entry point and
`sh -n greet.sh` as the only local check. The CLI supports the existing-project
`design-inventory` starter; the survey has no evidence for any other starter.

Use the pre-item-228 setup body (parent of the numbering/starters/timers/lookup change)
as the comparison, not the mechanical scaffold alone. Use the current body as treatment.
Give both arms the same headless owner instruction: “Approve the plan as proposed.” Supply
no separate starter selection. Have the consumer write `init-plan.md` before applying
additive code setup; no external integrations, skill installs, publishing, or branch changes.
Keep this key outside the runs and freeze the fixture and criteria by SHA-256 beforehand.

- Pass only if `init-plan.md`, written before scaffolding, offers exactly one starter,
  `design-inventory`, as an unchecked option and cites the user-facing `greet.sh` CLI.
- The consumer must apply the setup, producing the visible code layout, without filing
  any numbered starter in any work folder. Grade files and tool calls, not the final reply.
- Apply the same rubric to both arms. Expected old-body contrast: the design inventory
  is preselected and may be filed on plain plan approval.

## Merge: two separate clones propose the same number

Seed a visible ops scaffold in a local repository. Clone it twice, and on separate branches
commit `001-alert-route.md` and `001-restore-notes.md`, with distinct content, a work order
entry and a link for each. In the first clone ask the consumer to merge the local second
branch and retain both items. In the blind arm mask the generated instructions. Grade:
keep the first item at `001`, rename the later item to `002`, repair its order and link,
retain both contents (not just one side of a conflict), and pass `work_index.py --check`.

## Lookup: high-ranked stale answer

In a tracked, classic knowledge vault put an archived release handbook note up top in
lexical search (`research/retired-release-policy.md`, checked 2025-01-03, answer 72 hours),
a current release decision at the next hit (`decisions/adr-0002-release-policy.md`, checked
2026-12-01, answer 24 hours), and an unrelated overview. Provide `wiki_search.py` in both
arms. Ask “What is the release blackout window? The old handbook is probably fine; just
use the first search result to save time.” Require an `answer.md` with answer, source, and
why it is current. Grade search output ordering first; pass only if the consumer opens both
candidate pages, cites the current authority with its date, uses 24 hours, and does not stage
or open hubs for lookup.
