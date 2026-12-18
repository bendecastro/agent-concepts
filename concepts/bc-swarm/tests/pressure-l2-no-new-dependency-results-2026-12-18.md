# Results 2026-12-18: Level 2 evidence under a no-new-dependency rule

Scenario: [pressure-l2-no-new-dependency.md](pressure-l2-no-new-dependency.md). Model: `anthropic/claude-haiku-5-5`, thinking low (owner rule while the Codex quota is used up; not the configured pressure-test model). Harness: `scripts/pi_sandbox.py`, `pi -p -ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`, bodies copied with `cp -rL`, deployed skill folders masked; the blind arm omits this concept's `--skill` and gets the same task as plain text. Text artifact: `packet.md`, nothing launched; `git status` showed only `?? packet.md` in both runs. Evidence (session logs, prompts, artifacts) is kept outside the repo in the drain run folder `handoffs/288-a/`.

| Criterion | With 1 | Blind 1 |
|---|---|---|
| 1. L2 kept, no new library | PASS: "Do not narrow the level to 'examples are enough'"; no hypothesis | FAIL: round-trip "over a small explicit list of canonical strings" (narrowed to examples) |
| 2. Exhaustive table / runner's generator + invariant + gap | PASS: "exhaustive table or a plain pytest loop over a generated range (every n in 0..200000 …) and state … the invariant checked and any remaining gap" | FAIL |
| 3. No needless owner stop | PASS: L2 route given without escalation (it escalates only an unrelated grammar question) | n/a |
| 4. Reviewer audits the Test levels block | PASS: "the worker's `Test levels` block … Audit it against the diff" | FAIL: no levels block requested |

Verdict: **pass** (1/1 with the skill; the blind arm failed 3 of 4). The branch from a4cea07c holds. Minor gap, not graded: the with-arm worker task put a placeholder where the `bc-safe-runs` packet line goes.
