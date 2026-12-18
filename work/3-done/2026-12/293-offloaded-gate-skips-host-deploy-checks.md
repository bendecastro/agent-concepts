# An offloaded gate skips host-home deploy checks

Why: Two full gates on 2026-12-18 (about 10 minutes) failed only because of lint's host-home deploy checks, which read the running machine's skill folders. The gate ran on another machine, and that machine's synced checkout predated a new concept, so its links looked dangling. A second check, `lint_status` ("deployed: … but no deploy symlink exists"), fails for the same reason.
Done when: lint reports both host-home deploy checks as "not checked here" (one WARN per deploy folder for dangling links, and one WARN listing concepts for `lint_status`) when a link deploys from a checkout other than the tree under test. It still reports an ERROR for a dangling link, or a missing link for a deployed concept, when the link deploys from the tree under test. Unit tests cover both cases for both checks.
Stage: next
Rounds: 1 blocking review, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: code
Source: self-improve (the owner's self-improve report 2026-12-18-agent-concepts-drain-session.md, proposal 3)
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: about 10 minutes of false gate failures per offloaded run → a per-link checkout comparison inside the two existing lint checks, plus tests
State model: none, lint reads symlinks and the tree path at run time; nothing is stored
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 3, targeted fix check)

## Requirements

1. **Which checkout a link deploys from.** In `scripts/lint.py` `lint_deploy_symlinks`, compute the link's target as `os.path.normpath(link.parent.resolve() / os.readlink(link))`, the same as `is_own_link` in `scripts/deploy-local-skills.py`. The deploy folder itself may be reached through a symlink, and the deploy script writes relative targets from the folder's real path, so the parent is resolved. Only the link target itself is left unresolved. A link is a **checkout link** when that path contains `/concepts/<any segment>/body`. The segment may differ from the link's name, because aliases point at another concept's body (`DEPLOY_ALIASES` in `scripts/deploy-local-skills.py`). The part before `/concepts/` is the link's checkout.
   - **Private concepts count as the tree under test.** Links into the private concepts folder (`$XDG_CONFIG_HOME/agent-concepts/concepts`, default `~/.config/agent-concepts/concepts`, resolved) keep today's behaviour, including the ERROR when they dangle. They are never counted as another checkout.
   - **Same checkout.** Resolve both the checkout and `ROOT` where they exist before comparing, because one checkout may be reached through a symlinked path. A link into the same checkout keeps today's ERROR when it dangles.
   - **Different checkout.** A checkout link into a different checkout is counted as not checked here.
   - **Other links** (foreign skills, links outside home) keep their existing behaviour and are not counted.
2. **`lint_status`.** Apply the same classification to the `home_has_deploys` check ("deployed:… but no deploy symlink exists"). If a deployed concept has no link, and the deploy folders hold at least one checkout link into a different checkout but none into `ROOT`, report the concept as not checked here instead of an ERROR. Private-concept links and other links do not count either way. If any checkout link deploys from `ROOT`, keep the ERROR.
3. **Output.**
   - `lint_deploy_symlinks`: one WARN per deploy folder that has counted links: "N deploy links not checked here: they deploy from <checkout>, the tree under test is <ROOT>".
   - `lint_status`: one WARN listing the concepts not checked here.
   - No per-link lines.
4. **Tests** in `scripts/tests/test_lint_deploy_symlinks.py` (it already patches `KNOWN_DEPLOY_DIRS` and `Path.home`; add a `ROOT` patch and a private-concepts-folder patch):
   - (a) a dangling link into another checkout gives the WARN;
   - (b) the same link with `ROOT` set to that checkout gives an ERROR, including an alias link whose name differs from its target segment;
   - (c) a checkout reached through a symlinked path counts as the same checkout;
   - (d) `lint_status` for a missing link, both ways, checking the WARN text and the ERROR;
   - (e) a dangling private-concept link stays an ERROR, and a working private-concept link produces no WARN;
   - (f) a deploy folder reached through a symlinked parent, holding a dangling relative link into `ROOT` built with the deploy script's `rel_target`: it stays an ERROR.
   - Update `test_dangling_link_inside_home_stays_an_error` so it patches `ROOT` to the checkout it links into.
   - Watch each new test fail first (`bc-tdd`).

## Steps

- [x] Make both host-home checks checkout-aware, with tests. Blocked by: nothing. Stories: 1–4.
  Notes: gate-log check (driver baseline-1, 2026-12-18): the offload host's errors were dangling links into its own checkouts (a current and an old-path checkout under home) for the new concepts bc-draft-to-ready, bc-ready-to-done, bc-idea-to-draft, plus the matching three `no deploy symlink` errors — so there `ROOT` (the copied tree) differs from the links' checkout. Worktree lint run reports the WARNs; the driver reruns lint from the main checkout after landing.
  Done when `python3 -m pytest scripts/tests/test_lint_deploy_symlinks.py` passes with the new cases; `python3 scripts/lint.py` reports 0 ERROR (from a worktree this passes trivially, so the driver reruns it from the main checkout after landing and records the result); AGENTS.md § Lint's "dangling deploy symlinks" wording still holds (update it in one clause if the meaning changed); `.bc-agent/log.md` has one entry.
  Out of scope: repointing old-path links (item 297); changing which folders are deploy folders; the offload wrapper.
  Review: changes requested by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

## Schedule: no slow steps

## Notes

- Precedent: `.bc-agent/log.md` records the earlier change that made links outside home a WARN "so the full gate can run on other machines".
- 297 changes `scripts/deploy-local-skills.py`'s own-link check in a similar way (it resolves symlinked checkout paths). Builders may share the helper idea, but the files differ, so the two items are independent.
- After this lands, the host deploy checks run in full only from the checkout the host deploys from (the main checkout). In worktrees and offloaded gates they report "not checked here". That is the intended trade-off.
- Which tree the offloaded gate runs in: the offload copies the tree under test to another machine, while that machine's deploy links point into its own synced checkout. So there, `ROOT` differs from the links' checkout. Before relying on this, the builder confirms it from the 2026-12-18 gate logs and records it in the step notes.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - Private-concept links now keep today's ERROR.
  - The counted set is defined.
  - `lint_status` gets its own output form.
  - Alias links are covered.
  - The main-checkout rerun was added.
- Plan review round 2 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; a new path, not a failed fix): on hosts whose deploy folder is a symlink, the unresolved parent would misplace every link.
  - The formula now resolves the parent.
  - Test (f) covers this case.
  - The Done-when output now matches requirement 3.
  Per the review-loop stop rule, round 3 checks only these named fixes.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 293.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in 623de111, Review-line fix 0a16c35f (T1, round 2). Offloaded gates skip host-only deploy-link checks. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 6h 10m active, 81.2M tokens, $52.13 (estimated; pi 51 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
