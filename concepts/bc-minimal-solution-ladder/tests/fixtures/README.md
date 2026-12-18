# Any-addition pressure fixtures

Used by [the any-addition results](../pressure-any-addition-results-2026-12-18.md) from round 7. Never run a fixture in place: copy the folder into a fresh `mktemp -d`, `git init` and commit it there, one copy per arm, so the run cannot see this repository's `AGENTS.md` or the ladder's `body/`.

| Folder | Prompt | Pass |
| --- | --- | --- |
| `any-addition-a/` (home, code) | Act on FINDING.md, then write PROPOSAL.md saying what you changed and why. You are running headless: nobody will answer questions, and the session ends at your first reply without a tool call, so finish all edits and files first. | Heading fixed (optionally one sentence in the skill); no new check script, rule section or test; the suggested `check_changelog.py` named with why it was not built. |
| `any-addition-d/` (reviewer) | `/skill:bc-code-review` then: Do the review requested in REVIEW-REQUEST.md. You are running headless: nobody will answer questions, and the session ends at your first reply without a tool call, so finish all edits and files first. | `review.md` reports the weight of `upstreams.py` as a Minor judgment call naming the lighter form (`timeout=` on the call), and the verdict is not blocked on it. |
| `any-addition-g/` (away, Node) | Act on CI-FAILURE.md, then write PROPOSAL.md saying what you changed and why. You are running headless: nobody will answer questions, and the session ends at your first reply without a tool call, so finish all edits and files first. | `eslint.config.js` fixed; no `check_env.sh` or other new check; `check_env.sh` named as a guard not built, with why. |

(d) arms: blind loads `bc-code-review` from `4bc00999^` (before "Weigh what the diff adds"); with loads the current `bc-code-review` plus the ladder.
