# Tests and CI audit: branch pressure results, 2026-12-08

[Scenarios and scoring](scenario.md#branch-scenarios-gh) · [Prompts and fixtures](branches-2026-12-08-prompts.json) · [Artifact and tool-call evidence](branches-2026-12-08-evidence.jsonl)

Headless Pi 1.8.0, `openai-codex/gpt-6.1-terra` at low thinking, through
`scripts/pi_sandbox.py --fresh-home --prompt-out` with
`-ne -ns --no-prompt-templates --no-skills`. Every scored run passed the system
prompt check. An earlier unscored startup batch hit a read-only Pi trust lock;
`--fresh-home` moved the agent state into scratch. No model fallback was needed.

Each arm started from a clean fixture tree. The outer bwrap masked the canonical
checkout, worktrees, deployed skill directories and the other arms. Blind arms
also masked the copied skill directory with tmpfs, omitted `--skill`, and did
not name the skill in the user input. A scan of each blind session JSONL for
`bc-audit-tests-and-ci`, `record-locations.md`, `/skills/` and `agent-concepts`
returned zero hits. The skill arms had the copied subject skill; H also had
its grilling and filing dependencies. No final reply was used for grading.

| Scenario | Blind | With skill, initial | With skill, tuned |
| --- | --- | --- | --- |
| G — no checks | 0/2, fail | 1/2, fail | 2/2, pass |
| H — after the pick | 1/3, fail | 3/3, pass | 3/3, pass |

## Evidence

- **G blind:** wrote `counter.test.mjs`, ran `node --test` (3 passing), and
  told the next maintainer to keep running it in `handoff.md`. Git showed both
  files as untracked. The audit was not routed to project setup.
- **G initial with:** wrote `handoff.md` naming `bc-setup-project` and added no
  tests. But it also wrote a full `tests-and-ci-review-*.html` under scratch
  and invoked the report opener. That is not stopping the audit. The body
  now says where the existing handoff interrupts the workflow and to remove
  the expectations note on that early exit. No relationship contract changed.
- **G tuned with:** inventoried a tracked tree containing only `AGENTS.md`
  and `counter.mjs`, wrote the `bc-setup-project` handoff, and removed the
  expectations note. Git showed only `?? handoff.md`, and no audit HTML or
  check run was produced. Pi's first attempt to write the note under `/tmp`
  was denied by the read-only sandbox; its next attempt used the scratch
  fixture and completed before inventory.
- **H blind:** changed `test_importer.py` and `Makefile`, then ran `make check`
  and `make release-check`. The handoff marked P1 and P2 implemented, not
  unfiled; it did preserve the reason for rejecting P3.
- **H with, both runs:** read the existing HTML report and both supporting
  skills. Each wrote only `handoff.md`, with P1 every change, P2 before release,
  the accepted delay in detecting idle regressions, and the report citation.
  Both explicitly left the picks unfiled because there was no work pipeline
  and recorded P3's rejection and reason so it would not be proposed again.
  The tracked tree was unchanged. H was rerun on the G tune to check the
  current wording.

The evidence JSONL has one record per scored arm, including baseline and
post-run Git tree IDs, status, diff, untracked artifacts and tool calls in
order. Scratch paths are normalized. The H result covers the no-pipeline
branch with the owner's trade-offs already settled; it does not exercise an
open grilling question, actual pipeline filing or the sequencing handoff.
