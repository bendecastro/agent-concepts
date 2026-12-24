# The publish check treats a linked worktree as its main checkout

Why: `publish-check.py` compares the folder it is given with the folders in the publish policy. A linked worktree lives elsewhere, so the check answers "ASK" for a push that a rule covers. Agents that land work from worktrees learn to look past "ASK", and then a push goes out before anyone has a real answer.
Done when: for a linked worktree the check gives the same answer as for its main checkout, with the same branch, remote, action and excluded changes; a folder that is no repository, or a separate clone the policy does not name, still gets "ASK".
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve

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

- [ ] needs planning

## Outcome
