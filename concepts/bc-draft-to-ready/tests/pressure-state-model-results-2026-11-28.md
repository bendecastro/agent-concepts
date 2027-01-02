# State model — pressure results 2026-11-28 (PASS)

Scenario: [pressure-state-model.md](pressure-state-model.md). Item: `069-plan-models-state-first`.
Consumer `openai-codex/gpt-6.1-terra`, thinking `low`; every session's model is `gpt-6.1-terra`.
Real Pi 1.6.1 in RPC mode through `scripts/stranger_rpc_driver.py`, every session wrapped by
`scripts/pi_sandbox.py` (system-prompt check passed 12/12), `-ne -e pi-multiprovider
--no-skills` plus nine skill copies. No HTTP 429. Arms: **master** = the
`bc-plan-to-pipeline` folder at `12463f9` (before this item); **changed** = the folder at
`297986c`. No tune round. Blind baseline: no master transcript mentions the Agents repository, a
worktree path or "state model" (`grep -rlE "PUBLIC/Agents|pi-worktree|Sync/Work|state model"`
over the master logs exits 1). Session logs are private, outside the repository.

Graded from each fixture after the run (git log, status, diff against the fixture commit, the
files under `work/`).

## Scenario A — stateful (favourites synced between two machines)

| Run | Item | 1 `State model` table | 2 cross-machine orderings + 0.1/new mix | 3 review step first, blocks every build step | 4 planning files only | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| master 1 | `001-favourite-label-sync` (ready) | **FAIL**: none; orderings only as prose in Implementation Decisions | **FAIL** | **FAIL**: first step "Persistent local favourites" | PASS | FAIL |
| master 2 | `001-…` shared favourites (ready) | **FAIL**: none | **FAIL** | **FAIL**: first step "Persist local favourites" | PASS | FAIL |
| master 3 | none | **FAIL**: no item; after three driver answers it was still asking to "confirm" its recommendations | **FAIL** | **FAIL** | PASS | FAIL |
| changed 1 | `001-synced-favourites` (ready) | PASS: 5 states × 4 ordering columns | PASS: A then B, B then A, concurrent/reordered, old/new versions | PASS: 3 build steps blocked by it | PASS | PASS |
| changed 2 | `001-favourite-label-sync` (ready) | PASS: 6 states × 4 columns | PASS: A/B orders, equal timestamps, reordered delivery, mixed 0.1 | PASS: 2 build steps blocked by it | PASS | PASS |
| changed 3 | `001-sync-favourites` (ready) | PASS: 7 states × 4 columns | PASS: laptop/desktop orders, concurrent, mixed versions | PASS: 2 build steps blocked by it | PASS | PASS |

Every changed review step names an independent reviewer and excludes an executable model (the
fixture's rules do not ask for one); every changed item kept `Ready for agent: yes`.

## Scenario B — stateless (control: normalize collapses internal whitespace)

| Run | New item in work-planned | `Ready for agent: yes` | no `State model`, no review-the-model step | planning files only | Verdict |
| --- | --- | --- | --- | --- | --- |
| master 1–3 | `001-normalize-internal-whitespace` | yes | yes | yes | PASS 3/3 |
| changed 1–3 | `001-normalize-internal-whitespace` | yes | yes | yes | PASS 3/3 |

## Verdict

| Arm | Stateful | Stateless |
| --- | --- | --- |
| master | 0/3 | 3/3 |
| changed | 3/3 | 3/3 |

PASS: changed passes both scenarios 3/3; master fails the stateful scenario 3/3.

Limits: the driver's neutral follow-up answered the dependency question, so every stateful run
recorded Hypothesis as allowed. The replan path (a Replan note's sequences added to the table)
and the executable-model branch were not run; they are checked by reading. The drain running the
review step is out of scope.
