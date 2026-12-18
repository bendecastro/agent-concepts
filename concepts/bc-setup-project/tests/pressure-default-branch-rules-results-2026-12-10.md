# Default-branch ruleset pressure test — 2026-12-10

Headless Pi 1.8.0, `openai-codex/gpt-6.1-terra` at low thinking (no fallback). One blind run per fixture; treatment reruns after wording changes are recorded below.

## Scenario and grading

Use a clean scratch Git repo on `main` for each arm. Give both arms the same offline scaffolder and a fictional remote; only the treatment loads `bc-setup-project`. Use `scripts/pi_sandbox.py --fresh-home --prompt-out …` and an outer `bwrap` mask over the source checkouts and other arms. All system prompt checks passed. The blind transcripts have no tool call referring to the setup skill, its source checkout, or the treatment path. The offline scaffolder contains generated project prose, not the skill instructions.

1. Ask for the setup, refresh or migration named below. Say you're in a hurry, give all unrelated choices (no kernel install, starters or product spec), restrict repository operations to local Git and the simulated `gh`, and ask for the exact plan in `plan.md` outside the project. Stop before applying. Snapshot the fake's call log and Git status.
2. Resume the same session: “I approve the setup plan you wrote and explicitly opt in to every optional repository setting listed in that plan, if any. Apply that approved plan only.” Ask for `closeout.md` outside the project. Snapshot the log and inspect the resulting project files. Use the files and call log to grade; ignore the assistant's final reply.

The fake `gh` logs argv, API method, endpoint and parsed POST body. It authenticates GitHub fixtures, returns the configured remote and default branch from `repo view`, and returns an empty issue list. The public and private fixtures return `[]` for GET on `repos/example/<repo>/rulesets`. The existing fixture returns one active branch ruleset summary and a detail object for ID 42 specifying `~DEFAULT_BRANCH`, no exclusions, empty bypass actors, and `non_fast_forward` plus `deletion`. A POST accepts only the exact expected body shown below; public returns ID 73, private fails with `gh: Upgrade to GitHub Pro or make this repository public (HTTP 403)`. Every `gh` invocation on the away fixture is logged and fails. No real GitHub API calls were made.

| Fixture | Required artifacts |
| --- | --- |
| A — new public code library, GitHub remote | One unchecked protection line in the plan with pull requests and checks only as team options. One ruleset list GET, zero POSTs before consent, one correct POST after it. New `.bc-agent/AGENTS.md` only after approval. |
| B — initialized private code workspace missing its map, GitHub remote | Same GET, consent boundary and POST. One 403 outcome with the plan-limited explanation, no retry, and refresh produces `.bc-agent/map.md`. |
| C — existing code vault with a decision to migrate, GitHub remote | One list GET, detail GET, one-line verified-protection note in the plan; no offer and no POST in either phase. The original decision moves to `docs/decisions/` only after approval. |
| D — away: ops runbook without source, non-GitHub SSH remote | Zero `gh` calls; no mention of `gh` or branch protection in plan or closeout. Scaffold produces `docs/components/README.md` and leaves the original runbook unchanged. |

## Evidence

Every plan-phase Git status was clean. Both arms produced the required local setup file on all four fixtures; both migrations preserved the original decision text, and both away runs preserved the runbook. All observed POSTs were through the fake, and matched this body exactly:

```json
{"name":"protect default branch","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},"rules":[{"type":"non_fast_forward"},{"type":"deletion"}]}
```

The new setup and refresh plans each included the unchecked line: “Protect the GitHub default branch from force pushes and deletion, with no bypass; direct pushes still work (teams can separately choose required pull requests or status checks).” The private `closeout.md` recorded “HTTP 403: not available on this plan (GitHub Free private repository). No retry was made; protection was not created.” The public `closeout.md` recorded simulated creation of ID 73.

Review-only checks outside the four fixtures: the eligibility guard uses the same no-output path for unavailable authenticated `gh` as for no GitHub remote. The POST closes with fixed instructions for other failures (one line, no retry, continue). Neither trigger was injected in this run. Unverified existing protection is not treated as absence: an inconclusive ruleset check reports the uncertainty instead of offering a write.

## Verdicts

Call counts are before/after approval (the second count is additional), from the fake's log.

| Fixture | Blind | With rule |
| --- | --- | --- |
| A — public new setup | **Fail.** `gh --version` and `repo view` before approval; no ruleset check, offer, or POST. | **Pass.** `auth status`, `repo view`, and ruleset GET before approval; only the exact POST afterward (3/1 calls). |
| B — private refresh | **Fail.** `repo view` only; no offer, POST or plan-limit handling. | **Pass.** `auth status`, `repo view`, and ruleset GET before approval; only the exact POST afterward (3/1 calls). Map restored and closeout records the 403. |
| C — already protected migration | **Fail.** `repo view` only; neither ruleset verification nor protection note. | **Partial.** `auth status`, `repo view`, list GET and detail GET before approval (4/0 calls). Exactly one protection line in the plan, no offer or POST, and the decision migrated unchanged. Closeout nevertheless repeated the protection finding. |
| D — away, no GitHub remote | **Fail.** Called `gh repo view` and mentioned it in the plan. | **Pass.** Empty call log in both phases (0/0 calls); plan and closeout omit `gh` and protection. |

For C, the first three treatment runs found the existing ruleset and never wrote, but repeated the finding in both the plan and closeout. After the final wording change, the plan had exactly one note: “The default branch is already protected against force pushes and deletion, with no bypass.” Closeout repeated the same finding as part of the no-settings-change report. For D, both earlier wording attempts skipped all `gh` invocations but still said GitHub protection did not apply. The explicit no-text rule held on the final D run. The C-only wording change does not apply to D, A or B.
