# The publish check treats a linked worktree as its main checkout

Why: a registered linked worktree outside the policy's folder gets a false ASK. Repeated false alarms teach agents to ignore a real refusal. A folder inside scope can also reach the rules when Git cannot identify it.
Done when: with identical policy, remote, ref, action and changed paths, a registered checkout and its main checkout agree; neither a worktree's location alone nor an unanswered Git query grants permission. Policy changes from any checkout remain excluded.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: bug
Source: self-improve
Who else runs this: a mobile app's release worktree gets the main checkout's tag verdict; a configuration repository pushing a policy edit from a sibling checkout gets ASK.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: distinguish covered pushes from actual refusals → one Git identity check at the existing checker seam, not a hook or new policy syntax.
State model: none, each CLI invocation reads the current Git registration and policy for one verdict; no writes, saved identity, cache or later transition. Re-run after moving the worktree and check the new path without restarting anything.
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, second check, after a reviewer (GPT-6.3 Astra medium); all blocking findings closed

## Evidence

Observed 2026-12-24 at `b4230ae1`, in one long session (private reflection report of 2026-12-24, proposal 1).

- **The incident:** at 12:57 UTC an agent pushed this repository's `master` from a linked worktree. The check answered "ASK: no allow rule matches this repo/remote/branch 'master' for action 'git_push'", and the push stood in the same command, so it went out anyway. Asked again with the main checkout's path, the check answered "MATCH". The rule covered the push; the agent found that out afterwards.
- **The cause:** `concepts/bc-ready-to-done/body/scripts/publish-check.py`, `main()`: `if not any(repo == p or p in repo.parents for p in paths): continue`, where `repo` is the given folder and nothing looks up the main checkout.
- **How often:** 96 "ASK" answers in the owner's session logs from 2026-12-10 to 2026-12-24; 45 came from commands that mention a worktree or run folder. This is a text match; the 45 were not read one by one, so how many were wrong answers is not known.
- **What it would not have prevented:** another push that day followed an "ASK" caused by a misspelled action name. Holding a push back until the check says "MATCH" is a separate, private item (a pre-push hook in the owner's scripts), which needs this fix first so that it does not stop allowed pushes.
- **Existing cover:** none for worktrees. The check exits 2 on "ASK".
- **Watch for:** `policy_path_within(repo)` keeps changes to the policy file out of every rule. It must keep doing so for a worktree of the repository that holds the policy.
- **Cost (the filing agent's estimate):** one small change plus tests with a real linked worktree, under an hour with review.
- **Overlaps:** no open draft.

## Steps

- [x] **Match policy scope on the registered main checkout.** Blocked by: nothing.
  - Files: `concepts/bc-ready-to-done/body/scripts/publish-check.py`, `scripts/tests/test_publish_check.py` and records below. One CLI decision covers identity, exclusions and the remote query together; do not land a broader match before immunity.
  - Test to see fail first: a new fixture built on `policy_repo` adds a commit and a real outside `git worktree add` (leave `policy_repo` itself without commits); the bundled CLI currently gives ASK instead of the main path's MATCH. Exercise the forwarding `scripts/publish-check.py` too. Then one RED/GREEN cycle per behaviour below; for existing successes watch a disposable mutation fail. Keep the existing unborn-repository tests green. Use a disposable config and isolated Git environment, local-only origins, and a temporary directory enclosing every fixture with unconditional cleanup even on assertion failure.
  - Done when: observed return code and output agree with Requirements through both entry points; `python3 -m pytest -q scripts/tests/test_publish_check.py` passes, `python3 scripts/lint.py` has no errors and the integrating session's gate passes.
  - Out of scope: enforcing a push, changing rules, finding commits to pass as `--changed-file`, remotes or ref selection, hook installation, agent instructions.
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and scripts/tests/test_publish_check.py at 64e3902d 2026-12-24
  Gate: pass scripts/gate at 94e91f35 (2024 passed, 16 skipped) 2026-12-24

## Requirements

1. **Find the main checkout.** In the bundled checker, ask Git in the given folder for `rev-parse --show-toplevel` and `worktree list --porcelain -z`, with inherited `GIT_*` repository, worktree, common-directory and index variables removed. Use that same environment for every Git query, `configured_remotes` included. The top level must be one of the listed paths; the first record is the main checkout. If a query fails, the folder is no repository, its top level is not listed, or the first record is bare, answer ASK, exit 2. A submodule or a separate clone is its own repository; never climb to the one around it. This runs after the existing answers for a missing policy or parser.
2. **Match scope on the main checkout only.** In `if not any(repo == p or p in repo.parents for p in paths):` compare the main checkout. A policy that covers only the linked worktree's own location grants nothing. Remote, branch or tag, action, `when` and rule order stay as they are.
3. **A failed remote query is an ASK.** `configured_remotes` returns `None` when Git cannot answer, and today that falls through to the rules. Only a successful empty answer from the checked repository stays N/A.
4. **Policy changes stay excluded from every checkout.** Replace the single `policy_path_within(repo)` with the policy file's path relative to each listed checkout root that contains it. A policy path that cannot be resolved is an ASK. `exclude_changes_under` is unchanged.

### Tests

In `scripts/tests/test_publish_check.py`, on real repositories and worktrees, through both entry points where the file already does so. Watch each fail first; for a case that already passes, watch it fail with the guard removed.

- MATCH: a linked worktree outside the policy's folder; the same with a detached HEAD, from a subdirectory, through a symlink, and with a space in the path.
- ASK for a linked worktree: wrong branch, tag, action or remote; an excluded change; a policy path that covers only the worktree's own folder.
- ASK: a separate clone outside every allowed folder with the same remote; a plain folder inside an allowed folder that is itself no repository; a copied `.git` file in an unlisted folder; a failing `git remote`.
- `GIT_DIR` and `GIT_WORK_TREE` pointing at another real repository, once without remotes and once with one: the answer is about the given folder.
- Policy file in the main checkout, in the calling worktree and in a sibling worktree: a change to it is refused from each of them, and an ordinary change still matches.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 2 in a drain, 1 if starting proof reusable | starting baseline and integrated result | share each with the drain | build during baseline; closeout notes during final |
| Review round (1–3 min each) | 1 | one CLI behaviour change | both entry points and tests | prepare gate inputs |

## Notes

- Agent choice: use main-only scope rather than either path (a checkout location must not acquire authority); retain subtree matching for actual main roots. Checking Git registration beats guessing from `.git` or trusting a shared URL. No pre-push hook: authorization and enforcement are distinct. Private incident figures above are unverified here.
- Records: note the fix, evidence and edge check in `concepts/bc-ready-to-done/CONCEPT.md`, `index.md`, `.bc-agent/log.md` and `CHANGELOG.md` under Unreleased. No changed rule text or pressure row: the configured checker call in `body/publishing-preflight.md` and checker outputs keep their meanings; this is executable coverage. Check `concepts/bc-ready-to-done/RELATIONSHIPS.md` both ways; no new load, handoff or changed caller obligation, so leave `concepts/relationships.json` alone. This changes the drain's own checker: use the installed preflight contract and recheck before publishing; no test grants authority. Coordinate shared records with `340-landing-a-step-cleans-up-after-itself`.

## Outcome

`publish-check.py` applies the main checkout's policy to a linked worktree; a failed Git query asks instead of allowing, and policy changes stay excluded from every checkout (`d4f0018e`). Full gate at `94e91f35`: 2024 passed, 16 skipped.

Spent: 10h 12m active, 115.6M tokens, $116.61 (estimated; pi 88 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
