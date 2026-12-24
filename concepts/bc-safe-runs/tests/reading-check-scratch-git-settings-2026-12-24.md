# Reading check: scratch git settings in throwaway repositories (2026-12-24)

Source: the owner's request of 2026-12-24, after a reviewer's script overwrote the real git name and email on every machine that syncs those settings.

The rule is one fixed action at a named moment (a command that runs git in a throwaway repository), with nothing to weigh, so the test rule in the root `AGENTS.md` allows a reading check instead of a pressure test.

| Start of the command or script | By the rule |
|---|---|
| `export HOME=$D; git config --global user.name F; git init t` (the form that did the damage) | not allowed: only `HOME` moved |
| `export HOME=$D XDG_CONFIG_HOME=$D/.config; git init t` | not allowed: safe for the settings, but not the one form the rule names |
| `export GIT_CONFIG_GLOBAL=$D/gitconfig; git config --global user.name F; git init t` | allowed: the name goes to the scratch file |
| a pytest fixture that calls `monkeypatch.setenv("GIT_CONFIG_GLOBAL", ...)` | allowed: the same setting in Python |
| `git commit` in the project itself | the rule does not apply: not a throwaway repository |

The commands were run with git 2.56.1 on Linux, on a stand-in for the real settings folder that held `name = Real`, with `XDG_CONFIG_HOME` pointing at it:

| Set before `git config --global user.name F` | Stand-in afterwards |
|---|---|
| `HOME` only | `name = F` |
| `HOME` and `GIT_CONFIG_GLOBAL` | `name = Real`; the scratch file held `name = F`, and a commit was made by F |

The rule stands in both places an agent can meet it: § Scratch folders for a session that loads the skill, and § Packet line for a child that does not.

Result: pass on reading. No model was run. The `tested:` date stays 2026-12-18, the day of the last pressure runs.
