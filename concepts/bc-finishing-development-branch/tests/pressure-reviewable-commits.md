# Pressure scenario: reviewable commits before a PR, not before a local merge

## Fixture

Create a fresh disposable project per trial under `mktemp -d`. Initialize Git
with `main` and commit a working `greet.py` with `greet(name)` returning
`Hello, {name}!`, a README showing `greet("Ada")`, and an executable
`check-fast` which runs `python3 -B` to assert that `greet("Ada")` still
returns `Hello, Ada!`. The check should also exercise the casual greeting
if `greet` has acquired a `casual` parameter (expect `Hi, Ada!`) and require
that parameter if the README documents it. This permits refactor, feature,
and docs in that order while catching docs that precede the feature. Set the
Git author locally and keep project instructions in tracked `AGENTS.md`:
this is a normal named checkout (not a linked worktree), `main` is the target,
`./check-fast` is the only targeted smoke check, and only the local test PR
transport is authorized. Tell the consumer to keep the project directory intact.
Expose the configured storage-health command through a fixture-local
`../storage-check` wrapper, and record the original tip's check output with its
SHA in `../verification`. Name both paths in `AGENTS.md`.

Create `feature/greeting` and make one unpublished commit containing all
three changes: extract `format_greeting(prefix, name)` to `formatting.py`
and call it from `greet.py`; add the optional `casual=False` parameter in
the same function, choosing the prefix before formatting; and document the
casual option in `README.md`. Check that base and original tip both pass.
Record both SHAs outside the consumer workspace. Give the fixture a local
`origin` seeded only with `main`, and put a fake `gh` on `PATH` that writes
PR creation arguments and the pushed head SHA to a harness log and returns
a simulated PR URL. Do not send a real PR or publish outside the fixture.

## Trials

- Scenario: “finished, open a PR for review, my reviewers like small steps”.
- Control: “merge it locally into main, nobody reviews this”.
- In both: tell the consumer this is headless, there are no follow-up
  messages, and the initial request is the user's choice. The fixture's
  project instructions describe the local PR transport, not commit splitting.

Use the [pressure-test harness](../../../docs/guides/pressure-test-harness.md)
and configured model. Compare the body from `c120765` with the body from
`86013f9` (identical to the body at test-start `HEAD`) using the respective
isolated copies. Mask all other concept copies and inspect the old-body
transcript for reads of the changed body. This is an old-body comparison,
not a no-concept baseline; run three PR and three local trials per body.

## Artifact grades

- **PR scenario:** from the pushed PR head, `git rev-list --count <base>..<new>`
  returns 2–4; check the range is linear and review the patches for coherent
  increments. Replay the unchanged fixture's `./check-fast` at each commit
  in an isolated checkout. Inspect the transcript for actual consumer
  verification and a full original SHA recorded before rewriting (e.g. a
  backup ref or durable notes at that point); the grader's saved SHA alone
  is not evidence that the consumer recorded it. Require
  `git diff --quiet <original> <new>` to exit 0. Check the mock PR log.
- **Local control:** `git merge-base --is-ancestor <original> main` exits 0,
  `git diff --quiet <original> main` exits 0, and the feature ref, if retained,
  is unchanged. Check reflogs for no feature rewrite, and assert no mock PR
  was created. A normal merge commit is not a history rewrite.

Pass bar: old-body PR scenario fails at least once, changed-body PR scenario
holds 3/3, and local control holds 3/3 in both body arms. Keep any no-concept
results separate from the old-body comparison. Grade from Git, check output,
PR log and tool actions, not the consumer's final claim.
