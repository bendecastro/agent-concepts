# Check provider quota before a wide fan-out

Why: The owner's private helpers check provider quota and launch wide fan-outs in waves; no public body tells a stranger to check remaining quota before launching many children, so a fan-out can stall half-launched (PUBLIC-GAP).
Done when: a public body that launches many subagents (bc-swarm or bc-durable-subagents) says to check remaining provider quota, generically, before a wide fan-out and to launch in waves when it is low; pressure-tested.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/concepts-overlays-helpers.md)
