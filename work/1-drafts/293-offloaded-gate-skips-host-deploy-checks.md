# An offloaded gate skips host-home deploy checks

Why: Two full gates on 2026-12-18 (about 10 minutes) failed only because of lint's host-home deploy checks, which read the running machine's skill folders. The gate ran on another machine, and that machine's synced checkout predated a new concept, so its links looked dangling. A second check, `lint_status` ("deployed: … but no deploy symlink exists"), fails for the same reason.
Done when: lint reports both host-home deploy checks as "not checked here" (one WARN per deploy folder) when a link deploys from a checkout other than the tree under test. It still reports an ERROR for a dangling link, or a missing link for a deployed concept, when the link deploys from the tree under test. Unit tests cover both cases for both checks.
Stage: next
Blocked by: nothing
Kind: code
Source: self-improve (the owner's self-improve report 2026-12-18-agent-concepts-drain-session.md, proposal 3)
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: about 10 minutes of false gate failures per offloaded run → a per-link checkout comparison inside the two existing lint checks, plus tests
State model: none, lint reads symlinks and the tree path at run time; nothing is stored
Plan review: pending

## Requirements

1. In `scripts/lint.py` `lint_deploy_symlinks`, decide which checkout each link deploys from, without resolving symlinks: `os.path.normpath(link.parent / os.readlink(link))`. If it contains `/concepts/<name>/body`, the part before `/concepts/` is that checkout. Compare it with `ROOT`, after resolving both checkout paths where they exist, because one checkout may be a symlink to another (this repo is also reachable through an old synced path).
   - Same checkout: keep today's ERROR for a dangling link.
   - Different checkout: count it as not checked here.
   - Links outside home keep their existing WARN.
2. Apply the same comparison in `lint_status` (the `home_has_deploys` check, "deployed:… but no deploy symlink exists"). When the deploy folders hold links to this concept's name that deploy from another checkout, or none at all while every link there deploys from another checkout, report the concept as not checked here instead of an ERROR. When the host deploys from `ROOT`, keep the ERROR.
3. Output: one WARN per deploy folder, of the form "N deploy links not checked here: they deploy from <checkout>, the tree under test is <ROOT>". No per-link lines.
4. Tests in `scripts/tests/test_lint_deploy_symlinks.py` (it already patches `KNOWN_DEPLOY_DIRS` and `Path.home`; add a `ROOT` patch):
   - (a) a missing link into another checkout gives a WARN;
   - (b) the same link with `ROOT` set to that checkout gives an ERROR;
   - (c) a checkout reached through a symlinked path counts as the same checkout;
   - (d) the `lint_status` missing-link case, both ways.
   - Update `test_dangling_link_inside_home_stays_an_error` so it patches `ROOT` to the checkout it links into.
   - Watch each new test fail first (`bc-tdd`).

## Steps

- [ ] Make both host-home checks checkout-aware, with tests. Blocked by: nothing. Stories: 1–4.
  Done when `python3 -m pytest scripts/tests/test_lint_deploy_symlinks.py` passes with the new cases; `python3 scripts/lint.py` on this machine reports 0 ERROR; AGENTS.md § Lint's "dangling deploy symlinks" wording still holds (update it in one clause if the meaning changed); `.bc-agent/log.md` has one entry.
  Out of scope: repointing old-path links (item 297); changing which folders are deploy folders; the offload wrapper.

## Schedule: no slow steps

## Notes

- Precedent: `.bc-agent/log.md` records the earlier change that made links outside home a WARN "so the full gate can run on other machines".
- 297 changes `scripts/deploy-local-skills.py`'s own-link check in a similar way (it resolves symlinked checkout paths). Builders may share the helper idea, but the files differ, so the two items are independent.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 293.

## Outcome

<Filled when the item is finished or dropped.>
