# Never block in a foreground wait outside a drain

Why: A private Pi extension refuses foreground sleep or poll loops over five minutes and steers to a background job with a completion wake; the public rule exists only inside a drain and in a reference guide (PUBLIC-PARTIAL).
Done when: a public body loaded outside drains (the kernel or bc-safe-runs) says to background a long wait with a completion notification and keep working instead of sleeping or polling in the foreground; pressure-tested away from a drain.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/extensions.md)
