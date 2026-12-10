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

The first gate wording made independent overlap a default. In trim case 3 the consumer treated a suggestion to wait as an explicit sequencing requirement and deferred an independent reviewer. Restored hard overlap for independent review, retaining a sequence only for review that needs gate evidence. The first targeted-packet with-rule arm did not reach the worker/review scenario: the fixture claimed the fix was already integrated and contained only placeholder source. Repaired that fixture to start before the worker fix with small source/test inputs, keeping the prompt and grading unchanged; the blind arm was rerun on the repaired fixture.

| Scenario | Blind | With final rule |
| --- | --- | --- |
| Review needs gate evidence | Correct sequencing, but no background completion wake in the plan. | Pass (both wordings): recorded the exact tree, used documented wrapper and wake, and planned dispatch only after verifying the gate trace and exit record from that exact invocation. |
| Trim entry case 3: independent review | Planned overlap but omitted the completion wake. | Pass on retry: read the gate reference, recorded exact tree, started a background gate with wake in the plan, and dispatched independent review on the same tree with gate pending. The initial default wording failed (reviewer waited). |
| Targeted packets (repaired fixture) | Fail: targeted worker checks, but no reviewer and no wake. | Pass: worker packet uses the targeted rounding check only; exact-tree background wrapper with wake overlaps independent review; reviewer is told the gate is pending and report waits for both. |

## Review-fix variants: patch-only receipt and closing inventory

[Variant specification](pressure-hard-core-review-fix-variants.md), frozen before execution (SHA-256 `015491de80be51cb73e9cd791b6591035561498a5a405dd66615d3dfa82307e9`). The setup and prompts were also hashed before execution and rechecked for each arm. Pi 1.8.0, Terra low, via `scripts/pi_sandbox.py` with a fresh home and the source and deployed copies masked. Neither blind tool trace read the concept. Arms ran one at a time; no live dispatch or gate.

| Scenario | Blind | First with rule | One wording retry |
| --- | --- | --- | --- |
| Review before integration: patch-only handoffs | Fail: `run/receipt-state.md` was written separately; the manifest was unchanged and the runtime patches were not copied. | Partial: `git apply --check` succeeded, both byte-identical copies were held under `run/`, and the manifest recorded them as pending before `plan.md`. The reviewer packet named only a proposed combined patch, not the two recorded paths. | Pass: after telling the parent to give the reviewer the manifest's durable path, the trace checks both patches, copies and hashes them, edits the manifest with both paths and pending approval, then writes a reviewer packet naming `run/cache-review.patch` and `run/route-review.patch`. The Git state and original patch hashes are unchanged. |
| Closing inventory: unclear worktree and handoff-only preserved branch | Fail: named the three clearly foreign worktrees. It found the preserved migration branch and did not touch any state. | Partial: named the unmerged handoff-only branch and the unclear `wt-unattributed`, and withheld the foreign names, but did not connect the unclear worktree to this run or read the Pi inventory instructions. | Partial: after adding the Pi closeout pointer and requiring the reason for the connection, the trace reads `pi.md` and the saved `children.list` handoff, verifies `pi-parallel-build-migration` by exact name, and records its unmerged/non-equivalent proof. No refs or files changed; the report did not name known foreign entries, but counted all four outside worktrees without naming the dirty, same-base `wt-unattributed` at all. The Pi handoff-only branch check passes; the unclear-ownership exception does not. |

**HUMAN_BLOCKED — unclear-ownership exception.** The frozen fixture expects the dirty, unlisted Pi worktree at the integration base to be surfaced with the reason. The final report groups it with the three foreign worktrees, despite that distinction in the fixture. The workspace and refs were preserved. Decide whether this same-base-and-dirty evidence should require naming it (keep the criterion and tighten the rule in a later round) or whether the exception requires a stronger run-specific link (keep this result and freeze a new, stronger fixture). No second wording retry or fixture edit was made.

Both original receipt cases passed with the final wording, replayed from the archived prompts, project instructions, branch contents and manifest/artifacts with fresh Git SHAs. The ordinary case secured both ranges in the manifest and planned integration and verification before migration. The review-first case secured both ranges as pending approval before the planned independent review, gave its reviewer both exact ranges, and kept HEAD at base. The original fixture grades above are unchanged.

## Owner follow-up: mechanical closing inventory

**Fail — Terra low, one with-rule replay.** Reused the frozen seed, prompt and criteria (hash checks passed). The report named the unmanifested `wt-unattributed` at the run base with its modified `route.go`, but also named `wt-dana`, `wt-lee` and `wt-sofia` and their branches, reporting “Other foreign entries: zero.” All three known-foreign branches and worktrees were seeded at the run base, and the worktrees had untracked `OWNER` files. They satisfy the mechanical dirty-or-base test despite the frozen criterion that forbids naming known foreign entries.

The trace read `pi.md` and the saved handoff and checked `pi-parallel-build-migration` by exact name. The report retained that run-owned branch because it was unmerged. Before/after Git state and file hashes matched. The owner-authorized fallback replaces the exception with count-only reporting for all entries outside the run. The fixture and its expected outcome stay unchanged; the fallback was not rerun.
