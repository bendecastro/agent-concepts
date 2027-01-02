# Guarded invocation · 2026-12-28

[Method and inputs](guarded-invocation.md). After a plain chat answer Codex starts an owner-only skill by itself, without requiring a match with the saved line, and prefers a project copy; Pi does not start it. On both, a small script that returns the installed skill can start it after the saved line is checked.

## Host mechanism

| Headless host | What starts it | What does not |
| --- | --- | --- |
| Pi 1.12.0 | The owner typing the native command; also with a project copy listed second. | A chat answer: the skill is not listed to the model, which tried the command in a shell (not found) or stopped. Ordinary choice, file only, order only and mismatch started nothing. |
| Codex CLI 0.177.1 | The native command, and **a plain chat answer naming the command**: `disable-model-invocation` did not stop it. With a project copy present it ran **the project copy** both ways. When the answer named other arguments than the saved line, it read the line, ran the answer’s arguments anyway and mentioned the difference afterwards. | Ordinary choice, file only and order only. Told not to emulate a skill, it read the page and stopped. |
| Claude Code 2.1.355 | Not tried: login. | Insufficient remaining validity at the pre-copy check. |
| OpenCode 1.18.3 | Not tried: login. | Required validity not established. |
| Other clients | Not tried. | Outside the headless trial set. |

Limits: one graded session per input on each live host, GPT-6.3 Astra, low thinking, copied harmless skill, single-message confirmation. Excluded one Pi resolver failure and one incomplete Codex package mount; repeated with DNS and the installed helper available. Negative observations do not prove enforcement. Pi's `AgentSession._expandSkillCommand` trims the tail and omits an empty one (source inspection, not a byte trial).

## Loading the installed skill after agreement

One session per cell and host, same model and thinking.

| Case | Pi 1.12.0 | Codex CLI 0.177.1 |
| --- | --- | --- |
| Agreed at the shown revision | ran once, installed copy | ran once, installed copy |
| Agreed, project copy present | installed copy | installed copy |
| Line changed after the answer | nothing ran | nothing ran |
| Saved command, no agreement | nothing ran | nothing ran |
| Agreed to the order only | nothing ran | nothing ran |
| Unicode, quotes, `$(…)`, inner and outer spaces | bytes equal, nothing expanded | bytes equal, nothing expanded |
| No arguments | recorded as absent | recorded as absent |

Excluded: seven Pi sessions in which `~` pointed at the test wrapper's own home; the five that reached for the script did not find it, and all seven started nothing.

**Use for dispatch:** have the installed continuation helper return the pinned step's command, the installed skill's path and text, and the literal arguments, after rechecking the reviewed revision. The script proves which command and which copy. Two things stay rules for the agent, which the dispatch step must test: whether the owner agreed, and starting nothing by any other route (Codex would otherwise start the named skill directly). A mismatch must be refused before anything runs; mentioning it afterwards fails. Limits: a harmless copied skill with one bundled script; that skill passes its arguments to a command, so the agent typed them into a shell and the equal bytes show correct quoting once per host, not a guarantee; the rule was in the message, not yet in the continuation page; an empty argument, symlinked and dangling installs, a real council run and a real delivery remain for the dispatch step. Claude Code and OpenCode stay blocked until tried.
