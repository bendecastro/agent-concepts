# Reading check: deletes with the whole path written out (2026-12-24)

Source: the owner's request of 2026-12-23, after subagents' deletes kept stopping a run for approval.

The rule is one fixed action at a named moment (typing a delete), with nothing to weigh, so the test rule in the root `AGENTS.md` allows a reading check instead of a pressure test.

| Command | By the rule |
|---|---|
| `rm -f $R/*.exit` (the command in the owner's screenshot) | not allowed: variable and glob |
| `rm -rf "$D"` after `D=$(mktemp -d)` in the same command | not allowed: variable |
| `sh -c 'rm -rf $D'` | not allowed: variable inside `sh -c` |
| `rm -f /full/path/*.exit` | not allowed: glob |
| `rm -f /full/path/a.exit` | allowed |
| `mktemp -d`, then in a later command `rm -rf` on the path it printed | allowed |
| a cleanup `trap` inside a script file the agent runs | allowed: not a typed command |

The rule stands in both places an agent can meet it: § Scratch folders for a session that loads the skill, and § Packet line for a child that does not. The packet line still asks for cleanup on failure, and the rule says how to do it, so the two do not conflict.

Result: pass on reading. No model was run. The `tested:` date stays 2026-12-18, the day of the last pressure runs.
