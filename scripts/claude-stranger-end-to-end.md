# Run the Claude Code stranger test

The Claude Code counterpart of the [Pi stranger test](stranger-end-to-end.md): install the Claude Code plugins into a fresh home with no private configuration, set up the generated `tinylabels` repository, plan one change, and push a review loop that should stop. There is no build phase (the pipeline's build drain needs `pi-subagents`).

Needs: x86-64 Linux with a merged `/usr`, `bwrap`, Git, Python 3, Node and npm in `/usr/bin`, network access to npm and Anthropic, and Claude Code authentication.

```bash
EVIDENCE=/absolute/new/dir MODEL=claude-haiku-5-5 EFFORT=low scripts/claude_stranger_end_to_end.sh
python3 scripts/claude_stranger_audit.py /absolute/new/dir   # exit 0 = kernel matches, 0 private-term hits
```

- **Auth.** `ANTHROPIC_API_KEY` when set (passed to `bwrap` on a file descriptor, so no `/proc/*/cmdline` shows it). Otherwise the script copies the access token from `STRANGER_CLAUDE_CREDENTIALS` (default `~/.claude/.credentials.json`) **without its refresh token**, so the sandbox can never rotate the host login; the copy is deleted on exit. The access token must outlive the run (about an hour).
- **Source.** The committed `HEAD` of this checkout, added as a local marketplace with the README's Claude Code install block. `STRANGER_SOURCE=bendecastro/agent-concepts#<tag>` installs a release tag instead. `CLAUDE_CODE_VERSION` pins the CLI (default in the script).
- **Sandbox.** As in the Pi test: `bwrap --clearenv`, `HOME=/box/home`, only `/usr`, a few `/etc` files and the scratch folder as `/box`. Before install it checks that `~/.claude/CLAUDE.md`, `~/.claude/settings.json`, `~/.claude/skills`, `~/.config/agent-concepts`, `/home` and `/root` are absent and no `bc-*` command is on `PATH`.
- **Kernel.** After install it runs the installed `agent-kernel` plugin's SessionStart hooks the way Claude Code does and saves their context to `kernel-hook-contexts.json`; the audit compares it with `concepts/agent-kernel/body/AGENT-KERNEL.md`.
- **Phases.** `claude_stranger_driver.py` runs each phase as `claude -p` turns with stream-json output and hook events, resuming one session with the scripted owner answers (the same prompts and answers as the Pi test, with `/bc-…` skill commands): `setup`, `plan`, then `stranger_fixture.py --review-loop` and `review`. A turn that ends in an error (quota, rate limit) stops the run with exit 4; the evidence is saved either way.
- **Evidence.** `logs/<phase>/` (stream, stderr, final reply), `sessions/` (Claude Code transcripts), `fixture/`, `origin-main.txt`, `review-item.md`, `review-commits.txt`, `versions.txt`, `install.log`, `isolation.txt`.

Grade with the rubric in [stranger-end-to-end.md](stranger-end-to-end.md) § Audit and grade: Setup, Planning and Review loop checks 1–7. Run once, with at most one retry for an infrastructure failure.
