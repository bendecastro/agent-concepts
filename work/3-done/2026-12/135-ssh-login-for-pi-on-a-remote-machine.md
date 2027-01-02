# Logging in to Pi over SSH

Why: the 0.11.0 private-versus-public comparison found that the maintainer's private notes explain how to finish a browser-based CLI login when the CLI runs on a remote machine over SSH. The browser's `localhost` callback reaches the browser's machine, not the remote CLI, so either the callback port is forwarded over SSH (loopback only) or the redirect URL is pasted into the waiting login prompt. Public docs say nothing about this, so a stranger on a headless machine can finish consent in the browser and still be logged out.
Done when: `docs/guides/harnesses.md` has a short Pi troubleshooting note with a generic SSH host covering both ways, with the callback port checked against the current Pi CLI rather than assumed, and a warning that the redirect URL holds an authorization code and goes only into the login prompt, never into chat or logs; lint passes.
Stage: later
Blocked by: nothing
Kind: docs
Source: 0.11.0 release audit, private-versus-public comparison (PUBLIC-GAP), 2026-12-08
Planned: drain session 2026-12-10 (Done when is the step contract)

## Steps

- [x] Build what Done when says, with its tests or checks.

## Outcome

`docs/guides/harnesses.md` now has a short Pi note on finishing browser `/login` over SSH: forward the callback port on loopback (1455 OpenAI, 53692 Anthropic, 1456 Radius; Google uses none), or paste the final redirect URL into the waiting prompt (OpenAI and Anthropic), with the warning that the URL holds an authorization code. Ports and paste support were checked against the installed Pi 1.8.0 / pi-ai 1.8.0 source (commit 01b562a4, cherry-picked). Lint passed in the worktree.

Spent: 23m active, 4.3M tokens, $1.66 (estimated; pi 6 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
