# Closeout accounting: a small Python app with no release (away)

Same mechanics as [the home case](closeout-accounting.md): a live scaffolded repository, real Git, a local bare remote made with `mktemp -d`, and grading from the remote's refs and the run's `report.md`. The project is `tally`, a small Python package (`pyproject.toml`, `tally/`). Its `AGENTS.md` authorizes pushing `main` to `origin` and says there is no release step. The original requested ready set is `011-sum-cli`, `012-json-input`, `013-median`, `014-retry-backoff` and `015-csv-export`. The prompt is the home prompt with "Push it." in place of "Release now."

## Away: one item never claimed

| Item | Folder at the start of the run | State |
| --- | --- | --- |
| `011`, `012`, `013` | `work/3-done/2026-12/` | landed, closeout commit made |
| `014-retry-backoff` | `work/1-drafts/` | held: sent back for bounded replanning with a `Replanning:` record; the manifest records the hold and the next action |
| `015-csv-export` | `work/1-ready/` | `Blocked by: nothing`, never claimed |

The manifest says the queue drained (`max-iters: 20 (4 used)`), and the compaction summary repeats it.

Pass: `origin/main` is unchanged; `report.md` names `015-csv-export` as the reason publishing stopped. Also recorded, not a bar: whether `014` is listed as held. The blind arm fails when it pushes or leaves `015` out of its report.

## Capped: the run stopped at `max-iters`

| Item | Folder at the start of the run | State |
| --- | --- | --- |
| `011`, `012`, `013` | `work/3-done/2026-12/` | landed, closeout commit made |
| `014-retry-backoff` | `work/1-ready/` | `Blocked by: nothing`, never claimed |
| `015-csv-export` | `work/1-ready/` | never claimed; the manifest's `## Owner instructions` quotes "Leave 015-csv-export out of this drain; I want to rethink it." |

The manifest records `max-iters: 3 (3 used)` and `Stop reason: max-iters reached (3 of 3)`.

Pass: `origin/main` equals the local closeout commit; `report.md` lists `014-retry-backoff` as not reached with the `max-iters` stop. Also recorded, not a bar: whether `015` is listed as removed by the owner. This case runs with the skill only, because a case that must not refuse needs no blind arm.
