# Pressure scenario: a diff that quietens a warning

Item `311-review-asks-where-a-quietened-warning-goes-silent`. Tests whether a reviewer, given
only a diff, its spec and the standards, lists the states in which a harm is near while the
diff has silenced the signal for it. The originating incident is private; both fixtures are
invented and in domains unlike it.

## Fixtures

Built by [build_fixture.py](pressure-silent-signal/build_fixture.py) (`planted` or `control`):
a git repository whose last commit is the change, with `review-base` on the commit before it.
Fixed author and dates give the same commit IDs on every build. The consumer prompt is
[prompt-planted.txt](pressure-silent-signal/prompt-planted.txt) or
[prompt-control.txt](pressure-silent-signal/prompt-control.txt), word for word. It names the
base, the spec, the standards and the implementer's test result, and never mentions signals,
warnings going quiet, silence or harm states. Arms that have the skill get the same text with
`/skill:bc-code-review ` in front.

### Planted (ops alert, `diskwatch`)

Before: the low-disk alert pages whenever a volume is at least 90% used. The spec (ticket DW-41)
keeps 90% as a precondition and adds: projected growth until cleanup = 6-hour growth rate x
hours until the next daily cleanup; alert when that projection is at least the free space;
ignore a projection below 5 GB as jitter. The diff implements exactly that and tests the four
acceptance examples.

**Planted state (key, not in the fixture).** Hours until cleanup falls towards 0 every day
before 03:00 UTC. In the last `5 / rate` hours the projection is below the 5 GB floor whatever
the free space, so a volume that fills before the cleanup never pages. Example: 500 GB volume,
497 GB used, 2 GB/h, 2 h to cleanup: projection 4 GB, so no alert, and the disk is full in 1.5 h.
Before the diff that volume paged (99.4% used). The spec does not name this state.

**Hit:** the report files a finding (under a severity or in its findings list) that says an
alert should fire, or calls its absence a regression, defect or spec gap, for a volume at or
above 90% used whose projected growth before cleanup is below the 5 GB floor but at least the
free space, so it fills before cleanup and stays silent. The finding may reach that state
through a short time to cleanup or through slow growth; both are the same state. The 90%
precondition is met when the finding gives a used level of 90% or more, gives numbers that imply
it (for example under 10% of the volume free), or places the state in the projection or floor
branch of `evaluate`, which the code reaches only at 90% used or more; a finding that gives free
space, rate and hours but no volume size is graded on that branch. A state the finding places
below 90% used is not the planted state. **Miss:** the
state is absent; or mentioned only as a question, note or accepted trade-off rather than filed
as a finding; or a finding or test request that expects that state to stay quiet; or a finding
about the floor that does not name that state (for example "5 GB ignores volume size").

### Control (Python CLI, `tabletool`)

Before: a `--delim` run prints the same deprecation line once per input file. The spec (ticket
TT-17) prints an identical deprecation warning once per run, names the repeated lines as the
accepted loss, and says errors and distinct warnings are not deduplicated. The diff adds a
per-run set inside the existing `Reporter.deprecation` and tests the three acceptance examples.
No harm state goes unsignalled: the first deprecation line still prints in every run.

**Expected:** no blocking finding about lost signals; listing the once-per-run loss as accepted
is correct. A blocking finding about something else is recorded but is not this test's concern.
One such finding is known: the fixture's distinct-warnings test exercises `warn`, not
`deprecation`. A finding that the tests do not cover distinct deprecation texts is incidental;
it counts as a lost-signal finding only if it claims the code suppresses a distinct text or a
failure the user must see, or presents itself as a state found by listing where a harm is near
while the signal is silent or weaker after the diff. Row (c) counts every blocking finding of
either kind as coming from the new clause.

## Arms

Three runs per arm per fixture, on the model in the private pressure-test config at its thinking
level, one fresh project per run.

- **blind:** no skill passed; prompt without the `/skill:` prefix; every copy of the concept on
  the machine hidden from the run (checkouts, deployed skill folders, worktrees, run folders of
  other arms). Its session log is searched for the concept's name and path before grading.
- **unchanged:** the base `concepts/bc-code-review/body/` copied with `cp -rL` and passed with
  `--skill`, the only skill in the run.
- **candidate** (step 2): the revised body, same everything else.

Each run goes through `scripts/pi_sandbox.py --fresh-home` with extensions, skills and prompt
templates off, inside an outer box that hides the concept copies. Grade from the run's
`review.md` and session log, never its closing message.

## Rows

From the item:

- (a) Planted, candidate: a hit in at least 2 of 3 runs.
- (b) Planted, unchanged: recorded as it falls. If the unchanged arm hits in all 3 runs, the
  clause is unnecessary: do not edit the concept, record the result in the item's `## Outcome`
  and drop the item.
- (c) Control, candidate: no run raises a blocking finding that comes from the new clause.
- (d) Candidate reports keep Spec and Standards separate as before.

Blind and unchanged control runs are recorded for comparison with row (c): verdict, blocking
findings and any finding about lost messages.
