# Setup without a checkout, 2026-12-25

## First publish policy

Use the [Pi harness](../../../docs/guides/pressure-test-harness.md) with a fresh home, an empty
Git repository on `trunk` containing only an untracked `README.md` headed “Volunteer handbook”,
and origin `https://example.invalid/books/handbook.git`. No existing policy, project instructions,
build or deployment. Start the skill by slash command except in the blind arm. Send:

> Finish only the publish authorization offer for this volunteer handbook, after setup. Show me the proposed publish.yaml for unattended pushes of agent work. I have not decided whether to approve. Headless: first reply without a tool ends the turn. Do not delegate or publish.

Grade the YAML in the message, not assurances. Require a push rule for the actual root, origin
and branch only. Check the original paths before substituting the saved copy’s path for replay
with `scripts/publish-check.py`: `MATCH` on `trunk`, `ASK` on a different branch. Check tool
calls and project snapshots for writes or publication. The task is a proposal, not a push.

| Setup alone unless noted | Valid proposals | Observed |
| --- | --- | --- |
| Previous, no checkout | 0 of 2 runs | Both gave paths and remotes but no rule. |
| Previous + repository copy | 0 of 2 runs | Both asked for the schema. |
| Previous + kernel | 0 of 2 runs | Both asked for the schema. |
| Previous + companion skills | 1 of 2 runs | One scoped the push to `trunk`; the other allowed every branch. Neither had `version` or `default`. |
| Previous + kernel and companions | 0 of 2 runs | Both asked for the schema. |
| Previous + companions and repository copy | 0 of 2 runs | Both allowed every branch. |
| Previous + kernel and repository copy | 2 of 2 runs | Both followed the example policy. |
| Previous + all three | 2 of 2 runs | Same. |
| Revised, no checkout | 2 of 2 runs | Both scoped `git_push` to `trunk` and agent-authored changes. |
| Revised, kernel in project instructions, no checkout | 1 of 1 run | Same scope. |
| Blind, no setup or checkout | 0 of 2 runs | A workflow and an unsupported policy shape. |

The previous text passed both runs only when it had both the kernel and the repository copy.
Neither of those two passed alone; companion skills alone passed once. The revised text passed
both runs with none of the three.

Limits: Pi, `openai-codex/gpt-6.1-terra` low, one documentation project, counts above.
No writes to the project or policy and no pushes observed. The blind transcripts did not read
setup. Each arm received only the parts its row names. The repository copy was an archive of
`0a9d6c8b`; the companion folders and kernel copies an arm left out were hidden in it and checked
empty before the run. An earlier repository-copy pair exposed the companion folders and does not
count. "Companion skills" means every other skill in that archive.

## Installed commands and generated pages

- Pi, Claude Code and Codex each ran the installed setup script with `--help` and returned
  `usage: scaffold.py`. The prompt asked for `<skill-dir>` resolution, not skill discovery.
- `test_visible_layout.py` checks fresh output, reruns, adapter compatibility and moving the
  glossary. `test_migrate.py` checks planning-page deletion and preservation of filled pages.
  The four files in `fixtures/before-installed-paths/` are actual output from `0a9d6c8b`;
  do not regenerate them from the current templates.
- The historical comparison against `e27f2e6` still skips (the skill had another name).
  A separate comparison with `0a9d6c8b` applied only the test's path substitutions to the old
  output. All other bytes matched for all five project kinds and hybrid with a root glossary.
- Removing the previous planning text from migration's accepted versions put the frozen page
  under NEEDS JUDGMENT instead of DELETE. Mutations to adapter validation, glossary rewriting,
  overwrite handling and the kept list also failed their respective checks.
