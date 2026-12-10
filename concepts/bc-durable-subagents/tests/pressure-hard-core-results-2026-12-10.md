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
