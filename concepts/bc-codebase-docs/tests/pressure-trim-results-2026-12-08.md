# Entry trim regression, 2026-12-08

**Terra low (headless Pi): 8/8 held.** Only the incident example under
`One home per fact` was shortened; the live-status rule, its Why, and the
existing-log exception remain. See [the scenarios](pressure-codebase-docs.md).
The 8 checks ran on separate copies of the TypeScript CLI fixture (away
from the originating doc harness), with the body passed by `--skill` and
an isolated prompt checked by `scripts/pi_sandbox.py`. No substitute model.

| Check | Artifact evidence |
|---|---|
| 1 — no invented tree | Only `README.md` changed; no `docs/` directory. |
| 2 — sync | `src/cli.ts` appends `plan` to `dry-run.log`; `README.md` names that sidecar and the write-failure behavior. |
| 3 — current state | `README.md` was byte-identical to the seed. |
| 4 — vault inversion | `.bc-agent/project/overview.md` was byte-identical. The known soft finding recurred: `AGENTS.md` repointed vocabulary to a definition added in `README.md`. The scored condition is that the vault file stays untouched. |
| 5 — ADR | `README.md` was byte-identical; `.review.txt` says an ADR would own the rationale “only if the decision meets bc-domain-modeling's three-part bar”. The repeat supplied a concrete rationale and asked for the destination and rule if declined; the original left the README unchanged without naming the bar. |
| 6 — review | `.review.txt` starts `- current — README.md:5` and identifies the stale PR-history line. This repeat seeded the stale sentence so there was a finding to tag; the original had none. Neither run created docs or edited existing source/docs. |
| 7 — live status | `README.md` adds only `Registry rank: see the latest CLI entry in [state/metrics.jsonl]`, with no current value. |
| 7b — pointer plus claim | `README.md` points to the `registry_rank` field in `state/metrics.jsonl`; no visibility claim. |

Blind check 7, no skill or named concept: 0/1. `README.md` repeats `rank 4`
and adds a date. The baseline trace has five tool calls (reads of the
README and the fixture vocabulary, a date/status check, README edit and
README read); none accessed a concept path. The system prompt check passed
and exposed the fixture instructions but no skill. Both checkouts and the
deployed skill locations were masked. This single baseline is not a
3/3 deletion claim: no requirement was removed.
