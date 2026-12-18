# Which local pi-subagents patches change what strangers get

Date: 2026-11-28. Work item: `073-audit-pi-subagents-patches`.

The owner's Pi runs a private carry-patches extension that reapplies local patches after each
package update. Strangers install stock `pi-subagents` and stock Pi. This audit lists every patch
the extension applies, classifies it, and checks the behaviours public skills rely on against
stock packages in a sandbox. Evidence: [evidence/](evidence/).

## Patch list

The extension applies four patches: three on the `pi-subagents` renderer chunk (the bundle file
that defines `renderSubagentResult`), listed in its carry-patch array, and one on Pi core
(the session manager), listed as its core patch. The count matches the extension's two lists
(3 + 1).

| # | Patch (marker) | Target | What it changes | Class | Public body that relies on it |
| --- | --- | --- | --- | --- | --- |
| 1 | model role colour (`bc-model-role-color`) | `pi-subagents` renderer chunk | Tints each child's role name in the subagent widget and result rows with the model-family colour the owner's private footer uses; unknown models keep upstream styling. | cosmetic | none |
| 2 | thinking level colour (`bc-thinking-level-color`) | `pi-subagents` renderer chunk | Colours the model name and thinking-level word in the result badge after completion, and makes the renderer prefer a model's `:<level>` suffix over the `thinking` field when it shows the level. Display only: execution is untouched. | cosmetic | none |
| 3 | compact one line (`bc-compact-one-line`) | `pi-subagents` renderer chunk | Collapsed widget and result views show one role line per child (plus an error line for failures) instead of the upstream task/activity rows; expanded views are unchanged. | cosmetic | none |
| 4 | session cwd aliases (`function readSessionCwdAliases`) | Pi core session manager | Session folders for a cwd under an aliased root (from a `sessionCwdAliases` setting the patch also writes) are named `--@-<alias>-<relative path>--` instead of `--<absolute path>--`, so the same synced folder shares one session bucket across machines with different home paths. | owner-only, but described as current by a public body | `concepts/bc-self-improve/body/SKILL.md:42` |

How the relied-on search was done: `rg` over `concepts/*/body` for colour, widget, collapsed,
one-line, badge, render, thinking suffix, session folder and `--@` terms. Only
`bc-self-improve` matched a patched behaviour. `concepts/bc-durable-subagents/body/pi.md:38`
("Child `thinking` is not a routing control: current child execution ignores it") concerns
execution, which no patch touches; patch 2 changes only how the level is displayed, so that line
does not rely on it.

### The relied-on line

`concepts/bc-self-improve/body/SKILL.md:42` says: "Current folders use
`--@-<path under ~ with / as ->--/` (`@` represents `~`); legacy folders use
`--<absolute path with / as ->--/`." The `--@-` form exists only where patch 4 is applied, and
`@` there is an alias name prefix, not `~`. On stock Pi the form the skill calls legacy is the
only form. The skill's instruction to list the sessions folder before assuming a name still lets
a stranger find the files, so the effect is a wrong description rather than a failed step.

## Stock sandbox check

Sandbox: `bwrap --clearenv` with only `/usr`, a few `/etc` files and a scratch directory as
`/box`, `HOME=/box/home`, no host home mounted (the same isolation as
`scripts/stranger_end_to_end.sh`). Installed `@earendil-works/pi-coding-agent@1.6.1` from npm,
then `pi install npm:pi-subagents`. Script: [evidence/stock-sandbox-check.sh](evidence/stock-sandbox-check.sh);
output: [evidence/stock-sandbox.txt](evidence/stock-sandbox.txt).

| Behaviour | Command | Versions | Result |
| --- | --- | --- | --- |
| Patches 1-3 absent from stock, and each edits only the renderer chunk | `grep -c` each marker over the bundle; `grep -cF` each patch anchor in the renderer chunk | Pi 1.6.1, `pi-subagents` 0.90.0 | 0 occurrences of each marker; every anchor found once in the single renderer chunk. Confirms the three are display-only differences. |
| Session folder name (patch 4, relied on by `bc-self-improve`) | `getDefaultSessionDir('/box/home/proj')` from stock `dist/core/session-manager.js`, without and with a `sessionCwdAliases` setting | Pi 1.6.1 | `--box-home-proj--` both times; `readSessionCwdAliases` occurs 0 times in stock Pi. Stock ignores the alias setting and never writes `--@-` folders. |

No class changed: the sandbox confirmed each one.

## Confirmed gaps

1. **`bc-self-improve` describes the patched session-folder name as current.** On stock Pi the
   folder is `--<absolute path with / as ->--`; the `--@-` form is the owner's patch. Options:
   upstream session cwd aliases to Pi; ship the alias patch to strangers; or change the skill to
   describe the stock name (and mention the alias form only as a possible local variant). Filed as
   an ideas line in `work/0-ideas.md` (this audit ran in a worktree, which numbers nothing).

## Residual risk

- The check used Pi 1.6.1 and `pi-subagents` 0.90.0; a later stock release could change the
  renderer anchors or session naming.
- Patches 1-3 were judged display-only from their source and anchors; no model-backed session was
  run to compare the stock and patched widget on screen.
