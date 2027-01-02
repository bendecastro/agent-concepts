# Install instructions match what installs

Why: the README's "install all" and uninstall commands leave out three released skills. Other first-use instructions name commands that a public install does not have, and `--skip` still installs a skill under its old name.
Done when: a new user who follows the README gets and removes every public skill, and every command the README and the guides name exists after a public install.
Stage: now
Blocked by: nothing
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: bug
Who else runs this: a handbook author who installs every skill from the README and later removes them; a contributor on a service project who runs the deploy script and leaves one skill out.
Source: repository report 2026-12-26
Planned: directly by the driver 2026-12-26
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: two hand-kept lists drifted → have the existing generator or a test keep them equal to the public skills. Rejected: a second generator, a new guide page
State model: none, documentation and one filter over a list
Plan review: none: small fixes with quoted evidence; the diff gets an independent review

## Requirements

1. The README's install-all and uninstall lists hold every public skill (`concepts/public-skills.json`), and a check fails when they drift. Reuse `scripts/install_packs.py` if it fits.
2. Where the README and guides give a Pi user a first command, they use the form that works in Pi (`/skill:<name>`), without repeating it on every mention.
3. The README says that `bc-setup-project` needs `python3`.
4. `docs/guides/pipeline.md` names only commands that a public install provides.
5. `deploy-local-skills.py --skip <skill>` also leaves out that skill's old names. `--skip <old name>` leaves out only that name.
6. The README describes `--uninstall` as the script behaves: it removes every link into this checkout's skill bodies, including handmade ones.
7. The guides say how to start the council from a public Pi install, and do not promise a roster question that some councils do not ask. Check the installed `pi-subagents` package before stating what its own `/council` does.
8. README claims about when guardrails run and which skills passed a pressure test match `concepts/bc-performance-guardrails/body/SKILL.md` and `docs/status.md`.

Out of scope: skill bodies, `scripts/lint.py`, and testing an upgrade between releases (368-upgrades-between-releases-are-tested).

## Steps

- [x] **Instructions and the skip option match a public install**. Done when: the list check fails on the old README and passes on the new one; the skip test fails on the old script and passes; each other requirement is met and quoted in the handoff.

## Outcome

The README's skill lists match what each command installs, and a test fails when they differ (`feadd04e`). The review asked for one clearer sentence, which was taken. Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 7h 3m active, 121.8M tokens, $110.39 (estimated; pi 37 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
