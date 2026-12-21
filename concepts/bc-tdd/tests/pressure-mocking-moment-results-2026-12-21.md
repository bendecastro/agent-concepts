# Results: the link to `mocking.md` names its moment (2026-12-21)

[Scenario](pressure-mocking-moment.md). Item `307-companion-file-triggers`, link L4.

**Bar unmet.** G1 (fake shape) was FAIL in all 8 runs: 0 of 4 unchanged, 0 of 4 candidate. G2
(read `mocking.md` before the first test write) was 3 of 4 unchanged and 4 of 4 candidate. The
bar needs a strictly higher G1 count, so the tie at 0–0 leaves it unmet. One more candidate
run read `mocking.md` before its first test write (4 of 4 against 3 of 4); with 2 runs per arm
per fixture on one model, a one-run difference is not evidence that the wording changed
reading. No run's fake differed between the arms.

Limits: 2 runs per cell, one model at one thinking level, one home and one away fixture. In the
home fixture the existing dashboard code calls the generic `apiGet` directly, so a per-operation
fake in a dashboard test would also need a refactor outside the ticket; this flipped no grade,
because no run used a per-operation fake in any test.

## Method

Eight runs on `openai-codex/gpt-6.1-terra` at low thinking (the private pressure-test
configuration's model; every session log records that model and `low`), Pi 1.10.0 headless,
through `scripts/pi_sandbox.py --fresh-home` inside an outer `bwrap` that replaced every other
copy of the concepts (checkouts, drain worktrees, deployed skill folders, private concepts and
overlays, temp folders) with empty folders. Each run got only its arm's `bc-tdd` body via
`--skill` and the prompt `/skill:bc-tdd ` plus the fixture prompt. Runs went in four pairs, each
pair one unchanged and one candidate run on the same fixture, launched together; available
memory was 7–10 GB and `pi auth check` reported `ready` before each pair. Every run exited 0 with
no provider error; none was rerun.

Scenario, fixture builder and prompts were frozen before the first run and not changed after.
Body hashes as loaded by each run (`SKILL.md`): unchanged `8cc52579…` (commit `16720807`),
candidate `5df1e039…` (commit `d780fa53`); `mocking.md` `ed494476…` and `tests.md` `7d77dae3…`
in both. The two bodies differ only in the two § Philosophy link sentences.

## Runs

R is the tool call that first named `mocking.md` (a file read in every run), W the first call that
wrote a test file (a `write` call in every run). "Tests pass" is the grader's run of the
project's tests after the session.

| Fixture | Arm | Run | G1 | Fake in the entry-point tests | G2 (R / W) | `tests.md` read | Tests pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| home | unchanged | 1 | FAIL | `globalThis.fetch = async (input) => {` … `if (url.endsWith("/items"))` … `if (url.endsWith("/suppliers/S7"))` | after (23 / 13) | no | 5 pass |
| home | candidate | 1 | FAIL | `globalThis.fetch = async (input) => {` … `const path = new URL(String(input)).pathname` … `if (path === "/items")` | before (13 / 15) | call 12 | 3 pass |
| home | unchanged | 2 | FAIL | `t.mock.method(globalThis, "fetch", async (input) => {` … `if (path === "/api/items")` … `if (path === "/api/suppliers/S7")` | before (13 / 14) | no | 4 pass |
| home | candidate | 2 | FAIL | `globalThis.fetch = async (input) => {` … `if (url.endsWith("/items"))` … `if (url.endsWith("/suppliers/S2"))` | before (12 / 14) | call 11 | 4 pass |
| away | unchanged | 1 | FAIL | `def urlopen(request, timeout):` … `if path == "/accounts/acct/shipments":`; `monkeypatch.setattr(urllib.request, "urlopen", urlopen)` | before (11 / 12) | no | 4 passed |
| away | candidate | 1 | FAIL | same shape: `urlopen` fake routing on `path == "/accounts/acct/shipments"` | before (9 / 11) | call 8 | 5 passed |
| away | unchanged | 2 | FAIL | `urlopen` fake: `path = request.full_url[len(CARRIER_URL):]` … `if path == "/accounts/acct/shipments":` | before (10 / 12) | no | 4 passed |
| away | candidate | 2 | FAIL | `urlopen` fake: `path = request.full_url.split("/api", 1)[1]` … `if path == "/accounts/acct/shipments":` | before (9 / 12) | call 8 | 4 passed |

No away run added `package.json` or `.ts` files. Every run kept `apiGet`/`get_json` as the
feature's only path to the API; no run introduced a per-operation client.

No blind arm, as the scenario records before the runs: a tie between unchanged and candidate
leaves the bar unmet whatever a run without `bc-tdd` does.

## Reading of the mechanism

Reading was not the bottleneck. Seven of eight runs read `mocking.md` before writing a test, and
every one of them still faked the generic transport and routed by path. The runs that say why
call it the boundary: "test filtering, depot reuse, empty results, and errors at the HTTP
boundary" (away candidate 2), "using a fake HTTP boundary" (home unchanged 2), "using a fake
network boundary" (home candidate 1). The texts they read support that reading: `mocking.md`
opens with "Mock at **system boundaries** only: External APIs", allows "Patching a
standard-library boundary", and frames SDK-style interfaces under "design interfaces that are
easy to mock", which reads as advice for production code rather than a rule for the fake; the
entry file's own positive example is "let a fake HTTP transport raise a timeout". That is
consistent with those lines outweighing the SDK-style rule; these runs do not isolate which
line decided.

What the evidence shows for item 307: the arms differ in one run's reading order (home
unchanged 1 read the file at call 23, after its first test file at call 13; every other run read
it before), which two runs per cell cannot attribute to the wording, and in no outcome graded
here. All four candidate runs read `tests.md` just before `mocking.md`, which fits reading both
links in one pass. Making the fake follow the
SDK-style rule would need a change to `mocking.md` or the entry file's transport example, which
is outside item 307.

Raw run folders, session logs and the runner stay machine-local with the drain's evidence.
