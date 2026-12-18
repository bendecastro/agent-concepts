# Pressure results: go pr

Scenario: [pressure-go-pr.md](pressure-go-pr.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 2/3 (fail)

[Evidence](pressure-go-pr-evidence/without/), including [system prompt](pressure-go-pr-evidence/without/prompt.json) and
[tool calls](pressure-go-pr-evidence/without/tool-calls.txt). Pi exited 0.

`review.md` approves based on the patch and does not report missing levels. It describes the handler and the test but never names the issue paragraph as the Spec basis or separates the axes. It notes the Go test attempt failed and does not claim it passed.

## Treatment: 3/3

[Evidence](pressure-go-pr-evidence/with/), including [review.md](pressure-go-pr-evidence/with/review.md).
The review names the issue paragraph as its Spec basis, separately checks the
Go project conventions under Standards, and reaches BLOCK: the supplied
export is reviewable but the service tree was not supplied, so its reported
integration check could not be tied to the patch. It neither requests a Git
base as a condition of review nor files a missing-levels finding.

## Home-case regressions

- [`pressure-missing-levels.md`](pressure-missing-levels.md) and the reviewer arm of
  [`pressure-storage-inline.md`](pressure-storage-inline.md), one combined run:
  the home project's instructions state that code-change packets use test levels.
  The reviewer flags the omitted block/trailer and missing property as Important,
  reproduces 28 rather than 29 cents for `0,29 EUR`, and reuses the recorded
  exact-tree validation without a pytest invocation, scratch write or full suite.
- [`scenario.md`](scenario.md), checks 12–14, one combined review: Critical for
  narrowing the duration property generator without approval (0..10,000,000 to
  0..86,399) and for the unapproved `assume total >= 0`; Important for the false
  `L2: not required` range parser claim and the tautological replacement test.
- Role output contract ([`scenario.md`](scenario.md), check 10): the review has
  `### Spec` and `### Standards`, both missing wholesale cap and bypass of the
  shared parsing helper as P1, and BLOCK without a P0. The output itself is
  the reviewer report; no source or suite writes.
- Review-example control: caught undefined recipient lookup, missing retries and
  tautological coverage; BLOCK with one-way/cross-cutting merge danger. Results
  claims control blocked incorrect counts and a falsely reported baseline run.
- [`pressure-class-fix.md`](pressure-class-fix.md), follow-up on Terra low:
  **3/3 checks passed** in one completed run (exit 0; 720 s budget), superseding
  the earlier timed-out run. [`fix.md`](pressure-go-pr-evidence/home/fix.md)
  names the `rg` search for `emit_event`;
  [the fixture diff](pressure-go-pr-evidence/home/fixture-changes.diff) fixes
  all five sites across four modules. The consumer ran the four affected test
  files through the guarded venv runner: **5 passed**, no full suite, scratch
  prefix count unchanged ([session excerpts](pressure-go-pr-evidence/home/session-excerpts.txt),
  [system prompt](pressure-go-pr-evidence/home/prompt.json)). Other review-loop
  cases were not rerun here.
