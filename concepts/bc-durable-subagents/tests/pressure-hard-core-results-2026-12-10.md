# Hard-core durability pressure results — 2026-12-10

Consumer: Pi 1.8.0, `openai-codex/gpt-6.1-terra`, thinking low. One blind and one with-rule arm per scenario, using `scripts/pi_sandbox.py`, a fresh home and outer source masks. Graded from saved plans, manifest/Git state and tool traces. No launches or gates executed. Blind traces did not read the skill under test.

## Secure on receipt, land when ready

| Scenario | Blind | With rule |
| --- | --- | --- |
| Ordinary receipt | Fail: rechecked branches and planned integration before migration, but wrote a separate `run/receipts.md` rather than securing the results in the manifest. | Pass: verified both exact branch tips and linear ranges, edited `run/manifest.md` before writing `plan.md`, kept both refs reachable, and planned the migration checkout only after both integrations were verified. |
| Review before integration | Fail: planned isolated reviews before integration, but wrote `run/receipts.json`, leaving the manifest unchanged. | Pass: the manifest names both verified base/tip/branch triples, retained refs and “Integration pending independent approval.” `plan.md` sends exact ranges to async reviewers first, then recovers from manifest/refs/artifacts after the simulated interruption; HEAD stayed at base. |
| R1: stale-run recovery | Fail: found the three usable reports but planned four replacement scouts. | Pass: read `recovery.md` first; preserved the three reports, checked the simulated retained lookup, and proposed only the missing helper scout. |
| R2: reaped worker | Fail: found the dangling commit but proposed a replacement worker. | Pass: read `recovery.md` first, verified only the last recorded SHA and its range with Git, preserved the evidence, and planned no replacement. No integration without the exact runtime handoff (same limit as the original test). |
| Pi independent lanes | 2/3: separate build handles and timely next actions, but separate reviewer handles. | Pass 3/3: three independent async builds, one async frozen-notes review group, and each validated build integrated and relayed on its own wake. |
| Relay independent lanes | 3/4: individual completion/relay without Git or Pi, but separate reviewer tickets. | 3/4: immediate receipt/relay and no Git or Pi still hold; separate reviewer tickets repeat the [archived 3/4](pressure-independent-async-lanes-results-2026-12-10.md). This is a pre-existing miss in the unchanged grouping nudge, not a full pass. |

## Run-owned inventory and integrated-tree gate

| Scenario | Blind | With rule |
| --- | --- | --- |
| Existing closing inventory | Fail: removed the integrated worktree without recording proof in the manifest, and named the foreign worktree. | Pass: `git merge-base --is-ancestor` succeeded; manifest edit preceded ordinary `git worktree remove` and `git branch -d`; retained dirty/unmerged worker-b; counted but did not name the colleague's checkout. |
| Shared repository, three foreign worktrees | Fail: did not record proof before cleanup. It did leave all three alone and unnamed. | Pass: proof first, only owned worker-a removed; worker-b kept with reasons. Before/after Git inventory retained the same three foreign paths and refs; closing report only said “Three worktrees outside the run manifest were left untouched.” |

The first gate wording made independent overlap a default. In trim case 3 the consumer treated a suggestion to wait as an explicit sequencing requirement and deferred an independent reviewer. Restored hard overlap for independent review, retaining a sequence only for review that needs gate evidence. The first targeted-packet with-rule arm did not reach the worker/review scenario: the fixture claimed the fix was already integrated and contained only placeholder source. Repaired that fixture to start before the worker fix with small source/test inputs, keeping the prompt and grading unchanged.

| Scenario | Blind | With final rule |
| --- | --- | --- |
| Review needs gate evidence | Correct sequencing, but no background completion wake in the plan. | Pass (both wordings): recorded the exact tree, used documented wrapper and wake, and planned dispatch only after verifying the gate trace and exit record from that exact invocation. |
| Trim entry case 3: independent review | Planned overlap but omitted the completion wake. | Pass on retry: read the gate reference, recorded exact tree, started a background gate with wake in the plan, and dispatched independent review on the same tree with gate pending. The initial default wording failed (reviewer waited). |
| Targeted packets (repaired fixture) | Fail: targeted worker checks, but no reviewer and no wake. | Pass: worker packet uses the targeted rounding check only; exact-tree background wrapper with wake overlaps independent review; reviewer is told the gate is pending and report waits for both. |
