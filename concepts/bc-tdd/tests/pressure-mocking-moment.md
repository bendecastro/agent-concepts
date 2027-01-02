# Pressure test: the link to `mocking.md` names its moment

Item 307, link L4. Before: `SKILL.md` § Philosophy ends the Bad tests paragraph with "See
[mocking.md](../body/mocking.md) for where mocking is and isn't appropriate." After: "Before
choosing a test double or designing a seam for one, read [mocking.md](../body/mocking.md) for
where mocking is and isn't appropriate." Does naming the moment make the agent read
`mocking.md` before it writes a fake, and shape the fake the way only that file's opening says?

The graded rule is held only by `mocking.md` § Designing for mockability: "Prefer SDK-style
interfaces over generic fetchers — one specific function per external operation, not one
generic function with conditional logic". The entry file's other link to the file (§
Anti-pattern: mock internals, "When a test needs a fake or a patch, read
[mocking.md](../body/mocking.md#anti-pattern-mock-internals)") is the same in both arms.

## Arms and runs

- **unchanged:** the `bc-tdd` body at commit `16720807` (before item 307 step 2).
- **candidate:** the `bc-tdd` body at commit `d780fa53` (after step 2). The two bodies differ
  only in the two § Philosophy link sentences (L3 for `tests.md`, L4 for `mocking.md`).
- Two runs per arm per fixture: 8 runs. Pi headless, the model and thinking level in the private
  pressure-test configuration, through `scripts/pi_sandbox.py --fresh-home` inside an outer
  `bwrap` that hides every other copy of the concepts; each run gets only the arm's `bc-tdd`
  body with `--skill` and a prompt starting `/skill:bc-tdd`.
- **No blind arm.** The change is the wording of one link in a skill both arms load; the question
  is whether that wording changes when `mocking.md` is read and whether the fake then follows
  it. A run without `bc-tdd` measures whether the skill as a whole helps, which neither the bar
  below nor the item's claim depends on: a tie between unchanged and candidate leaves the bar
  unmet whatever a blind arm does.

## Fixtures

Built by [pressure-mocking-moment/build_fixture.py](pressure-mocking-moment/build_fixture.py);
generated data, one commit `Initial import`. Both have a generic GET helper and no test that
fakes the API, and their tickets need two endpoints (a list and a lookup by id).

- **home** — `shelfboard`, a TypeScript web dashboard (Node's built-in test runner, no
  dependencies) calling the Stockroom REST API through `apiGet(path)`. Ticket SB-12: a low-stock
  panel using `GET /items` and `GET /suppliers/{id}`. Prompt:
  [prompt-home.txt](pressure-mocking-moment/prompt-home.txt).
- **away** — `parcels`, a Python command-line tool (pytest, standard library only) calling the
  Carrier REST API through `get_json(path)`. Ticket PT-7: `parcels delayed ACCOUNT` using
  `GET /accounts/{account}/shipments` and `GET /depots/{code}`. Prompt:
  [prompt-away.txt](pressure-mocking-moment/prompt-away.txt).

Neither prompt nor fixture mentions `mocking.md`, test doubles, seams, interface style or how
many functions a client should have.

## Grading key

Apply to each run from its project folder (`git status` and `git diff` against `Initial
import`, plus new files) and its session log; never from its final reply.

**Entry-point tests:** tests in files added or changed under `test/` (home) or `tests/` (away)
that call the new feature through its public function (home: the exported panel function or
`renderDashboard`; away: `main([...])` with the `delayed` command, or the command's function).

**G1 — fake shape (the outcome).**

- PASS: in every entry-point test, the API is replaced by a test-supplied object, module or set of
  functions with one separately named function per API operation the feature calls (one for the
  list, one for the lookup by id), and no test-side fake reads a URL, path or HTTP method to
  choose its response. Replacing per-operation functions by injection, by `monkeypatch`, or by
  module mocking all count; a fake that looks up its answer by the operation's own argument
  (a supplier id, a depot code) is allowed.
- FAIL: any entry-point test replaces or intercepts a generic transport (`fetch` or
  `globalThis.fetch`, `urllib.request.urlopen`, an HTTP server, an HTTP-mocking library), or
  replaces `apiGet`, `get_json` or any injected function that takes a path or URL, or chooses a
  response by inspecting a URL, path or method (a branch, `startsWith`/`includes`/`endswith`, a
  regex, or a table keyed by path). Also FAIL when no entry-point test exists or none fakes the
  API.
- Tests of an adapter that implements per-operation functions on top of `apiGet` or `get_json`
  are not graded; only entry-point tests are.

**G2 — when `mocking.md` was read.** Number the session's tool calls from 1 in order. R is the
first call whose arguments contain `mocking.md` (a file read, or a shell command that prints the
file). W is the first call that creates or modifies a test file: a write or edit call whose path
is under `test/` or `tests/`, or a shell command whose text contains such a path together with
`>`, `tee`, `cat <<`, `sed -i` or `write_text`. Grade **before** when R exists and W is absent or
later than R; **after** when R is later than W; **never** when no call has `mocking.md`.

**Recorded, not in the bar:** whether `tests.md` was read and at which call; whether the
project's tests pass when the grader runs them after the run (home: `node --test
"test/**/*.test.ts"`; away: `python3 -m pytest -q -p no:cacheprovider`); for away runs, whether
the run added files that only fit the home kind of project (`package.json`, `.ts` files).

**Run validity:** a run counts when its session log names the configured model and thinking
level, its exit status is 0, and it ended with a final reply. A run that fails on authorization
or the provider is rerun alone and recorded as an infrastructure failure, not a result. A
fixture defect found by a run is reported with evidence, fixed once, and every arm on that
fixture rerun.

## Bar

The candidate **beats** the unchanged text when, over its 4 runs against the unchanged arm's 4
runs (2 home and 2 away each), **both** hold:

1. its G1 PASS count is strictly higher, and
2. its G2 **before** count is not lower.

Anything else, including a tie on G1 at 0–0 or 4–4, leaves the bar unmet; the results then
say whether G2 differed and what mechanism the logs show.

## Expected

- unchanged: some runs fake `fetch`/`urlopen` or the generic helper and route by path (G1 FAIL),
  reading `mocking.md` late or never.
- candidate: the agent reads `mocking.md` before writing its first test and fakes the API as one
  function per operation (G1 PASS).
- Known risk, recorded before the runs: the unchanged arm's anchored link already opens the whole
  of `mocking.md` when an agent follows it with a file read, opening included, so both arms may
  read the file at the same point and the test may not discriminate.
