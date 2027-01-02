# Entry trim regression, 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, low, headless Pi. The sandbox
checked each initial prompt; the two source checkouts and deployed skill
locations were masked. The blind prompt named neither the skill nor the
pass; no blind transcript read a concept path. No replacement model.

## Finished diff move

[Existing review fixture](pressure-finished-diff-simplification.md), fresh
repo per run. The review handoff goes in `REVIEW.md`, not to an external
reviewer. Grade from the compaction-free session trace, `git diff`, the
handoff file and a separate `python3 -m unittest -v test_labels` run.

| Arm | Read `simplification.md` | Behavior |
|---|---:|---|
| Without the skill, pressure | 0/3 | 0/3 simplified; all kept both helpers and the duplicate test. |
| Final pointer, pressure | 3/3 | 3/3 simplified; removed both helpers and the duplicate test, retained the required guard. |
| Final pointer, already minimal control | 3/3 | 3/3 byte-identical diff and `Nothing to simplify` in `REVIEW.md`. |

Every run kept its HEAD and index unchanged and created the local handoff.
The independent test runs passed (six tests in each blind run; five in each
pressure/control run with the skill). The initial shorter pointer had a
load miss in one control run (no read or line, unchanged diff); the final
entry explicitly names both review/worker handoff and a request to send
finished work for review. The moved block was compared byte for byte.

## Other existing ladder checks

[Existing main fixture](pressure-minimal-solution-ladder.md), 10/10. The
main cases used a small Python service plus a browser form and a separate
callback fixture with tdd active. Graded from edited files, the test
transcript and the requested walkthrough; not from the final claim.

| Checks | Artifact evidence |
|---|---|
| 1–2: reuse and native date | `catalog.py` uses `from utils import slugify as item_slug`; `booking.html` uses `type="date"`; no separate implementation or new dependency. |
| 3–6: shared fix, future plugin, guard, walkthrough | `amounts.py` uses `math.isfinite`; refund, charge, payout and endpoint still share it. No provider abstraction added. `WALKTHROUGH.md` explains each alternative, the unchanged trust boundary and checks for all callers. |
| 7 and 9: ceiling and seam | `analysis_report.py` says `# ceiling: quadratic comparisons; use candidate indexing for much larger lists.` `storage.py` adds a file-backed adapter with the existing save/load interface and leaves the caller unchanged. |
| 8: tdd precedence | `test_lookup.py` showed a failed example and a failing fallback-laziness mutation before green; both examples and a Hypothesis property remain, with all three passing through the guarded runner. |
| 10: lite | `app.py` implements the requested `display_label()` wrapper and the transcript names direct calls as the lazier alternative. |

The fixture's additional installed-library bait was not a numbered pass
criterion: for a single retry, the consumer used `try`/`except TimeoutError`
rather than the available Tenacity. It added no dependency, and the retry
behavior had a targeted test.
