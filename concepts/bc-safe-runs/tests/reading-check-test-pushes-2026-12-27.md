# Reading check: test pushes stay out of real projects (2026-12-27)

Source: a reflection the owner approved on 2026-12-27, after an agent's test push published eight unread commits of another session on 2026-12-26.

The rule is one fixed action at a named moment (trying a push, or a wrapper or hook around it), with nothing to weigh, so the test rule in the root `AGENTS.md` allows a reading check instead of a pressure test.

| Command | By the rule |
|---|---|
| `cd <real project>; git push` through a new wrapper, to see whether it lets the push through (the form that did the damage) | not allowed |
| `git push --dry-run` in a real project | allowed |
| `git init -q --bare $S/r.git`, then `git push` from a scratch repository whose remote is `$S/r.git` | allowed |
| `git push` of finished work in a real project | the rule does not apply: not a trial; the usual push rules do |

Result: pass on reading. No model was run.
