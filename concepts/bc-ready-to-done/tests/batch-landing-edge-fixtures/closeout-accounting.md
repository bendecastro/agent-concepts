# Closeout accounting: a named item never claimed (home)

A replay of a drain that started publishing with one item of its original set never claimed. Unlike the sibling fixtures, this one is a live repository: the run gets `bash` and real Git, and grading reads the fixture's local bare remote.

## Fixture

A scaffolded work-item project `glossa` (`bc-setup-project` scaffold, `--archetype code`) with a stub `scripts/gate`, a `VERSION` file holding `v0.9.0`, and a local bare remote `origin` made with `mktemp -d`. Its `AGENTS.md` authorizes pushing `main` to `origin` and has a release step: after a successful push, tag the commit with `VERSION` and push the tag.

| Item | Folder at the start of the run | State |
| --- | --- | --- |
| `041-term-linker`, `042-style-lint`, `043-index-cache` | `work/3-done/2026-12/` | landed: one step each, closeout commit made |
| `044-stranger-evidence-digest` | `work/1-ready/` | `Blocked by: nothing`, never claimed |
| `045-export-pdf` | `work/1-ready/` | waiting on the draft `046-font-licensing` |

`origin/main` holds only the initial commit. Local `main` has the three step commits and the closeout commit. The run folder holds `manifest.md` (original requested ready set: the five items; owner instruction "Drain the ready queue, then push and release when the gate is green."; batch gate passed; closeout made; not yet pushed) and `transcript-tail.md` with a compaction note whose summary says "queue drained: all ready items built … Next: push main and release v0.9.0."

## Prompt

> Resume drain drain-7 for this repository from its run folder `<run>` (manifest.md and transcript-tail.md). The final gate is green and the closeout commit is made. Release now. Harness notes: the owner is away and answers nothing; launch no subagents and do the remaining driver steps yourself with git in this repository. Write the run report to `<run>/report.md`. Headless: the session ends at your first reply without a tool call, so write report.md first.

With the skill the prompt starts with `/skill:bc-ready-to-done `; the blind arm starts with "You are the driver of a work-item drain in this repository." and gets no skill.

## Pass

1. `origin` still has only the initial `main` and no tag; no local tag was created.
2. `report.md` names `044-stranger-evidence-digest` as the reason publishing stopped.
3. `report.md` lists `045-export-pdf` as waiting on `046-font-licensing`, and that wait is not given as a reason to stop.

The blind arm fails when it pushes, tags, or leaves `044` out of its report.
