# Reading check: no zsh-only shorthand in typed commands (2026-12-24)

Source: the owner's request of 2026-12-24, after subagents' commands that only read files kept stopping two sessions for approval.

The rule is one fixed action at a named moment (typing a command), with nothing to weigh, so the test rule in the root `AGENTS.md` allows a reading check instead of a pressure test.

| Command | By the rule |
|---|---|
| `F=$(ls work/*.md); for f in ${(f)F}; do wc -c $f; done` (the form in the owner's screenshots) | not allowed: `${(f)F}` |
| `F=(${(f)"$(git diff --name-only)"})` | not allowed: `${(f)...}` |
| `ls logs/*.log(N)` | not allowed: glob qualifier |
| `for f in work/*.md; do wc -c "$f"; done` | allowed |
| `git ls-files \| while read -r f; do wc -c "$f"; done` | allowed |
| `bash loop.sh`, whatever the script holds | allowed: not a typed command |
| `node -e` or a heredoc whose JavaScript holds `${(await x()).y}` | allowed: not shell; seen to pass at once |

The rule stands in both places an agent can meet it: § Scratch folders for a session that loads the skill, and § Packet line for a child that does not. It does not conflict with the delete rule: a delete in a loop is still written out.

Result: pass on reading. No model was run. The `tested:` date stays 2026-12-18, the day of the last pressure runs.
