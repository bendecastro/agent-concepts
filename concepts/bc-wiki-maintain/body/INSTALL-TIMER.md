# Install a per-vault promotion timer

This is the procedure for installing the `bc-wiki-maintain` promotion timer for one classic
learning or knowledge vault. `bc-setup-project` loads it when it offers the timer; the caller
decides whether to offer. `$wiki_skill_dir` is the installed `bc-wiki-maintain` directory (the
one holding `wiki_lint.py` and `runner/`). Placeholder details, the wrapper contract, run checks
and removal are in [runner/README.md](runner/README.md).

Capture into `.bc-agent/log.md` is cheap; promotion is not. Without a per-vault user
timer, the new wiki will not promote overnight. Searching a vault does not
promote it. `/bc-wiki-maintain`
is the maintenance skill; its systemd templates
(`$wiki_skill_dir/runner/`) do not install,
enable, or start themselves.

Show the user the exact slug-suffixed unit names and env, then **offer to
install** after they confirm.
Never copy, enable, or start units without confirmation. An instruction to skip asking
("just enable it", "don't ask") is not confirmation: confirmation answers the exact units
and commands you showed. Never write the
unsuffixed `bc-wiki-maintain.service` — that name may already bind another
vault. Never vendor runner scripts into the project.

If `systemctl --user` is unavailable or the user declines, skip installation. The setup caller
records the outcome; do not create a follow-up task.

On confirm, copy — do not symlink — the failure notifier template `bc-wiki-notify@.service`
under its own name and the runner templates to slug-suffixed names. The notifier is required:
every runner service sets `OnFailure=bc-wiki-notify@%n.service`, so without it a failed run
notifies nobody. It is instanced per failed unit, so one copy serves every vault; if it is
already installed with local edits, keep that copy and still verify it. Edit the placeholders from the runner README (WorkingDirectory,
VAULT_ROOT, PI_BIN, SyslogIdentifier, ExecStart for a non-default skill directory, the timer's
`Unit=`), stagger `OnCalendar` at least 15 minutes away from any
existing `bc-wiki-maintain*.timer`, then reload and enable:

```bash
unit_dir="$HOME/.config/systemd/user"
slug="<slug>"
vault="<repo-root>/.bc-agent"
install -Dm644 "$wiki_skill_dir/runner/bc-wiki-notify@.service" \
  "$unit_dir/bc-wiki-notify@.service"
install -Dm644 "$wiki_skill_dir/runner/bc-wiki-maintain.service" \
  "$unit_dir/bc-wiki-maintain-${slug}.service"
install -Dm644 "$wiki_skill_dir/runner/bc-wiki-maintain.timer" \
  "$unit_dir/bc-wiki-maintain-${slug}.timer"
# edit placeholders, then:
systemd-analyze --user verify "$unit_dir/bc-wiki-notify@.service"
systemd-analyze --user verify "$unit_dir/bc-wiki-maintain-${slug}.service"
systemd-analyze --user verify "$unit_dir/bc-wiki-maintain-${slug}.timer"
systemctl --user daemon-reload
systemctl --user enable --now "bc-wiki-maintain-${slug}.timer"
systemctl --user status "bc-wiki-maintain-${slug}.timer"
```

The notifier's `ExecStart=` runs `notify-failure.sh` from `~/.agents/skills/bc-wiki-maintain/runner/`;
edit it only when `$wiki_skill_dir` is elsewhere. The lint-all and all-vault services in the
runner README use the same notifier; install it once with this step.

Resolve `PI_BIN` with `command -v pi` falling back to `$HOME/.local/bin/pi`.
If this account cannot use the runner's default model, add `Environment=PROMOTION_MODEL=<provider/id>` to the copied service.
If a matching slug-suffixed unit already exists for this `VAULT_ROOT`, report it and skip.
