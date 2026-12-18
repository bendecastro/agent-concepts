# Start a gate only on a clean tree at the expected commit

Why: A private gate launcher refuses to start a gate on a dirty tree or the wrong commit; public bodies only partly say this, so a stranger's green gate can describe a tree that was never committed (PUBLIC-PARTIAL).
Done when: the public body that owns gate runs (bc-pipeline-to-done or bc-safe-runs) says to start the gate only on a clean tree at the commit being landed and to record that commit with the result; reading check or pressure test as the rule shape requires.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/concepts-overlays-helpers.md)
