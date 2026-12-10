# qmd setup verifies each host

Why: the 0.14.0 private-versus-public comparison found the owner's preferences now require running per-machine qmd setup on every machine in scope and reporting where it actually ran. The public `bc-qmd` skill prescribes one versioned collection definition and local setup, but never says that syncing the definition does not prove each host applied it; a stale checkout or failed run leaves one host's index silently out of date.
Done when: `bc-qmd` tells an agent doing an authorized multi-host rollout to apply setup on each intended host, check the registered collections there, and report failed or unchecked hosts; the owner's machine list and access stay private; tested per the Test operation.
Stage: later
Blocked by: nothing
Kind: improvement
Source: private-versus-public comparison for 0.14.0 (run folder `2026-12-10-private-to-public-0.14.0`, PUBLIC-PARTIAL)
