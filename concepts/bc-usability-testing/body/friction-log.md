# Friction log format

One log per tester, in its artifact folder. One entry per friction point; a task can produce several.

```
### <tester>-<n> <one-line title>
Build: <version or commit>        Host: <app window, browser + panel, terminal, OS>
Size/zoom/theme: <e.g. 360x600, 125%, dark>     Input: <pointer | keyboard only | touch>
Fixture: <fixture name/version and the item(s) involved>
Task: <the persona task and its success condition>
Actions: <numbered list of exact actions, including wrong turns: keys pressed, text typed, click positions or the words clicked>
Expected: <what you expected to happen, and from which cue>
Observed: <what the interface did — only what you saw>
Inferred: <why it may matter — kept apart from Observed>
Consequence: <extra steps (count them), wrong result, lost work, gave up, none>
Task outcome: <succeeded | succeeded with friction | failed | stopped at limit>
Evidence: <before/after screenshot paths, or a short trace/recording for focus jumps and motion>
Reproducibility: <every time | n of m tries | once>
```

Count the cost: "closing the reader moved focus to the top of the list; seven key presses to get back" is evidence. "Users will find this annoying" is not.

Log friction when the task succeeds too: a backtrack, a wrong first action, a repeated step, a workaround, or waiting with no visible status each get an entry.

A step or retry limit reached is an entry: what you were trying, where you stopped.
