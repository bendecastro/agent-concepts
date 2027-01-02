# Validation

Run from the repository root. `bc-ready-to-done` reads this page to know what "validated" means.
Each stage has one owner.

## While working

Owner: the worker, job or reviewer. Run targeted checks only: typecheck, lint, and the unit
tests affected by the change (name the test files or IDs). The current target here is 60 s. Workers, jobs and
reviewers run no browser or e2e tests and not the full gate.
Why: each full run costs minutes and parallel workers multiply it; the full gate runs once on
the integrated tree.

```sh
python3 scripts/lint.py
python3 -m pytest -q <the affected test files>   # or the machine's guarded pytest runner
```

Try an installer by hand only under `env -i` with a throwaway `HOME`. Why: on 2026-12-26 two trial
installs replaced only `HOME`; `XDG_STATE_HOME` still led them to the real install record.

## Full gate

Owner: the session that integrates changes. `scripts/gate` holds every step (install,
typecheck, lint, all tests including every browser/e2e test, build) and runs them directly,
unless the clone configures a test command (below), so CI runs the same file on a clean checkout.

Before queuing a local gate for a clean, pushed commit, check the existing
[gate workflow](../../.github/workflows/gate.yml) once, for example with
`gh run list --workflow gate.yml --commit "$(git rev-parse HEAD)" --limit 1 --json headSha,conclusion,url`.
Reuse a successful run only if the full SHA matches, the inputs match and the required
checks actually ran. Record its URL with the tree and result below. A green branch name,
a skipped job or a pending run is not a pass. If the matching run is underway, follow it
rather than queue a duplicate when the schedule permits. Investigate failures; if evidence
is unavailable or not equivalent, run the gate locally. Never skip mandatory local,
machine-specific or pre-push checks.

**Text-only changes skip the local gate.** When every file changed since the last push ends in `.md`,
run `python3 scripts/lint.py`, push, then read the gate workflow's result for that commit in the same
session. If it fails, fix it before other work. Before a release, always run the full gate.
Why: on 2027-01-01 a local gate took 10 minutes for a few sentences, and GitHub runs the same one
after every push.

For a local run, start it in the background with a wake. This project's target is 300 s.
Never wrap the gate in `timeout`: an over-budget run must finish so you can see which stages were
slow.

A clone may name its own command for the tests, for example one that runs them in pieces on several
machines. Check with `git config --get gate.testrunner`. Set, it looks like this (`split-tests` is a
made-up command):

```sh
git config gate.testrunner 'split-tests --budget 300'
```

- **Set:** run `scripts/gate` itself, not through the machine's offload wrapper, even if its agent
  instructions say to wrap full suites. Lint and the portability check run first, then the command
  gets the test files as arguments. It exits non-zero unless every file passed, and prints a
  `=== file times:` line for each part in which a test ran, with every file of that part
  (`scripts/pytest_file_times.py` prints it). The gate fails and names each of its files that no
  such line reports. A file whose tests all skipped counts as reported if another file in its part
  ran a test; a part in which every test skipped prints no line, so the gate fails for its files.
  A command that does not exist fails the gate.
  Known gap: the only test in `concepts/bc-setup-project/tests/test_python_gate.py` skips on a
  machine whose Python cannot be relocated or cannot bootstrap pip, so a run in pieces can pass
  without it.
- **Not set** (CI, a new clone): the tests run whole. Run the gate through the machine's offload
  wrapper if its agent instructions name one.

Pass the target to a budget option of the configured command or the wrapper if there is one;
otherwise time the run.

```sh
scripts/gate
```

- Run it once per integrated tree and record the tree SHA (`git rev-parse HEAD^{tree}`) and
  the result in the work item's evidence. A parallel reviewer reports the gate as pending
  instead of rerunning it; the parent combines the gate result with the review verdict before landing.
  Why: the same tree gives the same result; a second run only adds minutes.
- Run one full gate at a time on a host; queue the others (an offload wrapper may do this).
  Why: two gates on one host slow each other and the owner's machine.
- For a flaky failure, rerun only the failing tests, never the whole gate in a loop.
- Investigate repeated overruns against the observed run times in `.bc-agent/AGENTS.md` under
  Step costs. File a follow-up when the slowdown is worth fixing. An overrun alone does not
  block feature work; the integrated gate still has to pass.

## Release

Owner: the session cutting a release. None yet: concepts deploy through symlinks, and
`scripts/portability-check.py` (inside the gate) covers the fresh-clone install path.

## Baseline checks

```sh
git status --short
```

- Do not claim build/test/runtime validation was run unless it actually ran.
- Add newly discovered canonical commands here and to `../references/commands.md`.

## Test levels

The `bc-tdd` skill defines these levels.

- Level 1: unit (example-based) tests — on.
- Level 2: property-based tests — required for logic with a statable rule. They run inside the
  project's test command, with no separate gate. Library: Hypothesis (installed by the CI
  workflow).
  Keep the local failure cache out of version control (Hypothesis already writes its own
  `.gitignore` inside `.hypothesis/`; add any other library's cache to `.gitignore`) and list
  it as Syncthing-ignored machine-local state.
- Level 3: off

<!-- Only the owner turns Level 3 (formal verification) on, one line per component: -->
<!-- Level 3: on — <component path> — <tool> <pinned version> — spec: <spec file> — command: <proof command> -->
<!-- A refused Level 3 suggestion is recorded so agents stop re-suggesting it: -->
<!-- Level 3 declined: <component>, <YYYY-MM-DD>, <reason> -->
