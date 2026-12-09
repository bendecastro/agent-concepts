# Offer default-branch rules during project setup

Why: GitHub warns about unprotected branches, and an agent's mistaken `git push --force` or branch deletion can wipe commits on the remote that other machines or people rely on. A ruleset that blocks force pushes and deletion of the default branch, with no bypass, stops that without changing a direct-push workflow. Requiring pull requests or passing checks would block agents that push straight to the default branch, so those suit teams, not a person working alone. On GitHub Free, rulesets work only on public repositories (private ones answer HTTP 403, "Upgrade to GitHub Pro or make this repository public"); checked 2026-12-09.
Done when: with a GitHub remote, `bc-setup-project` offers the owner a default-branch ruleset (block force pushes and deletion, no bypass) as an opt-in step, creates it with one `gh api` call after consent, reports a 403 on a private repository on GitHub Free as "not available on this plan" without failing setup, and mentions pull-request and status-check rules only as team options; skipped silently without a GitHub remote or `gh`; pressure-tested per the Test operation, including a project with no GitHub remote.
Stage: later
Blocked by: nothing
Kind: feature
Source: owner request 2026-12-09 (GitHub branch-protection notice; owner chose to protect their own repositories and file this item)

## Notes

- Ruleset body used on the owner's public repositories 2026-12-09: `{"name":"protect default branch","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},"rules":[{"type":"non_fast_forward"},{"type":"deletion"}]}` posted to `repos/<owner>/<repo>/rulesets`.
- Classic branch protection lets admins bypass unless "Do not allow bypassing" is set; a ruleset has no bypass unless one is added. Agents push with the owner's admin login, so only a rule without bypass applies to them.

## Steps

- [ ] Plan this item with `bc-plan-to-pipeline`.
