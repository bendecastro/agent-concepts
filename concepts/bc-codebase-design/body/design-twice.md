# Design twice

Before settling a costly-to-reverse interface or saved-data layout, compare two designs. This includes who owns a responsibility and what an interface hides. Build cheaper choices directly; carry forward settled choices without reopening them. Follow an explicit project exception or a quoted owner waiver, recording its scope and what you skipped. A deadline or an unquoted packet isn't a waiver.

Always write both drafts yourself in sequence. Record how you produced or plan to produce the pair.

- Give each design a different forcing rule (for example, minimize caller knowledge vs minimize stored state). Name the structural difference: a second spelling of the same interface won't expose a hidden assumption.
- Compare on paper, not in code. For each interface or layout, walk the same normal use, failure and likely change. Compare what callers must know, which changes touch one place, stored state and migration cost.
- List shared assumptions. Surface unresolved owner trade-offs rather than silently choosing. Record the loser and why it lost in the plan or change report.
