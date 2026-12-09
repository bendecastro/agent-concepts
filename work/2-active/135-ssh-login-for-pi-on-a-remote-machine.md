# Logging in to Pi over SSH

Why: the 0.11.0 private-versus-public comparison found that the maintainer's private notes explain how to finish a browser-based CLI login when the CLI runs on a remote machine over SSH. The browser's `localhost` callback reaches the browser's machine, not the remote CLI, so either the callback port is forwarded over SSH (loopback only) or the redirect URL is pasted into the waiting login prompt. Public docs say nothing about this, so a stranger on a headless machine can finish consent in the browser and still be logged out.
Done when: `docs/guides/harnesses.md` has a short Pi troubleshooting note with a generic SSH host covering both ways, with the callback port checked against the current Pi CLI rather than assumed, and a warning that the redirect URL holds an authorization code and goes only into the login prompt, never into chat or logs; lint passes.
Stage: later
Blocked by: nothing
Kind: docs
Source: 0.11.0 release audit, private-versus-public comparison (PUBLIC-GAP), 2026-12-08
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:55 +00:00

## Steps

- [ ] Build what Done when says, with its tests or checks.

## Outcome

<!-- Fill when done or dropped. -->
