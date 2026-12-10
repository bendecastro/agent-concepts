# Offer default-branch rules during project setup

Why: GitHub warns about unprotected branches, and an agent's mistaken `git push --force` or branch deletion can wipe commits on the remote that other machines or people rely on. A ruleset that blocks force pushes and deletion of the default branch, with no bypass, stops that without changing a direct-push workflow. Requiring pull requests or passing checks would block agents that push straight to the default branch, so those suit teams, not a person working alone. On GitHub Free, rulesets work only on public repositories (private ones answer HTTP 403, "Upgrade to GitHub Pro or make this repository public"); checked 2026-12-09.
Done when: with a GitHub remote, `bc-setup-project` offers the owner a default-branch ruleset (block force pushes and deletion, no bypass) as an opt-in step, creates it with one `gh api` call after consent, reports a 403 on a private repository on GitHub Free as "not available on this plan" without failing setup, and mentions pull-request and status-check rules only as team options; skipped silently without a GitHub remote or `gh`; pressure-tested per the Test operation, including a project with no GitHub remote.
Stage: later
Blocked by: nothing
Kind: feature
Source: owner request 2026-12-09 (GitHub branch-protection notice; owner chose to protect their own repositories and file this item)
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium

## Notes

- Ruleset body used on the owner's public repositories 2026-12-09: `{"name":"protect default branch","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},"rules":[{"type":"non_fast_forward"},{"type":"deletion"}]}` posted to `repos/<owner>/<repo>/rulesets`.
- Classic branch protection lets admins bypass unless "Do not allow bypassing" is set; a ruleset has no bypass unless one is added. Agents push with the owner's admin login, so only a rule without bypass applies to them.

## Requirements

Owner's answers 2026-12-10 (`1a 2a 3a 4a`):

- The offer is one opt-in line in the setup plan the owner already approves (new project, or the init/migration plan for an existing one); no separate question after scaffolding.
- It applies to existing projects too: when `bc-setup-project` runs on an already initialized project (migration or refresh), the same check and offer happen.
- Before offering, one read-only `gh api repos/<owner>/<repo>/rulesets` (plus the ruleset details as needed) checks for a ruleset that already blocks force pushes and deletion on the default branch; if one exists, setup says so in one line and makes no offer.
- The logic lives in the skill's instructions (the agent runs `gh`); `scaffold.py` stays offline and unchanged.
- Skipped without a GitHub remote or without an authenticated `gh` (the survey already checks both), and said nothing about.
- After consent, one `gh api --method POST repos/<owner>/<repo>/rulesets` with the body in Notes. A 403 is reported as "not available on this plan (GitHub Free private repository)" and setup continues; any other failure is reported in one line and setup continues.
- Pull-request and status-check rules are named only as options for teams, never offered by default.

## Steps

- [x] Ruleset offer in `bc-setup-project`. Write the requirements above into `concepts/bc-setup-project/body/SKILL.md` where the survey checks GitHub readiness and where the init/migration plan is presented (and `migrate-existing-project.md` if that is where existing projects get their plan). Done when the skill text covers: read-only existing-ruleset check, the opt-in plan line, the single POST after consent, 403 and other failures reported without failing setup, team options mentioned only as such, silent skip without a GitHub remote or `gh`. Out of scope: `scaffold.py` changes, classic branch protection, any other repository settings.
- [x] Pressure test per the Test operation (blind baseline vs with the change, pressure-test model), using a fake `gh` on PATH that records calls and answers per fixture: (a) public GitHub repo without a ruleset: the plan offers it, one POST after consent, none before; (b) private repo answering 403: reported as plan-limited and setup finishes; (c) a ruleset already present: one-line note, no offer, no POST; (d) away fixture: project with no GitHub remote: no `gh` call and no mention. Blocked by: Ruleset offer in `bc-setup-project`. Done when results are filed in `concepts/bc-setup-project/tests/` and the concept's status frontmatter is updated. Out of scope: calls to the real GitHub API.

## Outcome

`bc-setup-project` now checks for an existing default-branch ruleset (read-only `gh api`) before the plan, offers one unchecked opt-in line in the new-setup, refresh and migration plans, runs the single POST only after the owner ticks it, reports a 403 as plan-limited and other failures in one line without failing setup, and says nothing without a GitHub remote or authenticated `gh`. An inconclusive check suppresses the offer. Pressure test on openai-codex/gpt-6.1-terra (low), fake `gh` logging calls: blind 0/4; with rule 3 pass and 1 partial (already-protected repo: no offer or POST, but the note was repeated at closeout) (`concepts/bc-setup-project/tests/pressure-default-branch-rules-results-2026-12-10.md`). Tests run in the batch gate.

Spent: 37m active, 8.3M tokens, $3.45 (estimated; pi 4 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
