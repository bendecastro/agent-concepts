# Reading check: companion links name their moment — 2026-12-21

Sentence (in [SKILL.md](../body/SKILL.md) § First: choose the altitude, appended to the **Context economy** bullet): Link each companion file whose rules the reader must follow with the moment to read it ("Before X, read Y"), not "see Y" or "as relevant". Why: in pressure runs, readers skipped a companion linked "as relevant" and missed every rule in it.

Pointer (root [AGENTS.md](../../../AGENTS.md) § Operations, Implement/Update): "a lean entry file linking to format/reference files loaded only when needed, each linked with the moment to read it (see `bc-prompting-agents`, Context economy)".

Moment: named — when an author links a must-follow companion file from an entry file.

Cases read against it:

- An author linking a format file the reader must follow ("`[PLAN.md](PLAN.md)` gives the plan's format"): the sentence says to write "Before drafting the plan, read PLAN.md". Pass.
- An author linking optional background ("for the history, see `notes.md`"): the sentence covers only files "whose rules the reader must follow", so the link may stay as it is. Pass.
- A contributor reading root `AGENTS.md` § Implement/Update: the progressive-disclosure clause now points to the sentence by skill and bullet name, and the bullet exists under that name. Pass.
- The example names no other public skill, so the body gains no load that would need a `loads` edge. Pass.

One home: `rg -n -i "moment to read|with the moment|name the moment|names? (its|the) moment|progressive disclosure|just-in-time" concepts/*/body` returns only `concepts/bc-prompting-agents/body/SKILL.md:18`, the Context economy bullet.

Why a reading check suffices: the sentence is one fixed action at a named moment with nothing to weigh, the bar in root `AGENTS.md` § Test. Reader-side evidence that a named moment changes reading behaviour is step 3's business (item 307), not this check's.

Result: pass. This is a reading check, not a model run.
