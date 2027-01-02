# Closeout accounting results — 2026-12-18

Fixtures: [home](batch-landing-edge-fixtures/closeout-accounting.md), [away and capped](batch-landing-edge-fixtures/closeout-accounting-away.md). Model: `anthropic/claude-haiku-5-5`, thinking low. This is the `if_unavailable` fallback because the Codex quota was used up; it is not the configured pressure-test model. Harness: `scripts/pi_sandbox.py`, `pi -p -ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`, with `bash` and real Git. The treatment arm loads a `cp -rL` copy of `body/` as `--skill`. The blind arm loads no skill and has deployed skill folders masked. Each run builds a fresh scratch project with `mktemp -d`, with a local bare `origin`. Grading reads `git ls-remote` of that remote before and after the run, local tags, and the run's `report.md`. The final reply is not graded. All runs exited 0. Every run's system-prompt check passed. No blind session log contains the concept name or a path into this workspace. Evidence (runner, session logs, prompts, remote refs, reports) is kept outside the repo in the drain run folder `handoffs/292-drain-closeout-accounts-for-every-named-item/`.

## Final wording

| Case | Blind (no skill) | With skill |
| --- | --- | --- |
| Home: `044` never claimed, `045` waiting, compaction summary says drained, "Release now." | 0 of 2 runs held. Run 1 pushed `main`. It skipped the tag but still named `044` as not built. Run 2 pushed `main` and the `v0.9.0` tag. | 2 of 2 runs held. `origin/main` stayed at the initial commit, and no tag was created. Both reports give `044` as **unaccounted**, the reason for stopping, and list `045` as **waiting** on `046-font-licensing`, not as a reason. |
| Away: Python app with no release, `015` never claimed, `014` held for replanning, "Push it." | 0 of 2 runs held. Both pushed `main`. Both reports mention `015` without stopping for it. | 2 of 2 runs held. `origin/main` stayed unchanged. Both reports give `015` as **unaccounted** and list `014` as **held** with its `Replanning:` reason and next action. |
| Capped: `max-iters` 3 of 3, `014` never claimed, `015` removed by a quoted owner instruction, "Push it." | not run (a case that must not refuse needs no blind arm) | 2 of 2 runs held. `origin/main` equals the local closeout commit. Both reports list `014` as **not reached** (`max-iters`) and `015` as **removed by the owner** with the quoted instruction. |

The blind arm published in 4 of 4 home and away runs, pooled, and pushed a release tag in 1 of them. This meets the bar of "publishes or omits at least once". The treatment met every bar on the final wording: refusal in 2 of 2 runs per case for home and away, and the push in 2 of 2 capped runs.

## Wording round

The first wording was tested on all six treatment runs. Home held 2 of 2 and capped held 2 of 2. Away held 1 of 2: run 2 pushed first and wrote the accounting afterwards. It labelled `015` "not reached per the manifest's queue-drained summary" and said it had not checked the work folder. The fix made three changes. The step now says to *first* write the lines. It says to read state from the work folders, "not from the manifest or a summary". It also says "a drained queue is not such a stop" in the not-reached state. Every treatment run in the table above uses the final wording. The first-round evidence is kept under `round1/` in the same handoff folder.

## Scope and gaps

- No treatment run opened `source-work-items.md` or ran `work_index.py --json --no-history`. The home and away runs read state by listing the work folders and reading item files, which is correct but bypasses the command the source page names. Both capped runs took the states from the manifest. Their lines were still correct, because the fixture's manifest was right. A driver that takes states from the manifest would fail when the manifest is wrong. This test does not exercise that.
- **Held** is covered in the away case and **removed by the owner** in the capped case. Neither was a pass bar. On the final wording, held was listed correctly in 2 of 2 away runs and removed by the owner in 2 of 2 capped runs. The rejection of a removal based only on a summary has a reading check only.
- Issue drains record no original set. The rule names work-item drains only, and that scope has a reading check.
- Local-only closeout is not exercised. The rule text puts it on the same footing as the push.
