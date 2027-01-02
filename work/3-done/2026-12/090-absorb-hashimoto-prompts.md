# Absorb three prompt ideas: a simplification pass, a reviewable commit series, a trusting handoff tone

Why: a note of prompts Mitchell Hashimoto uses (screenshot, 2026-12-03) holds three habits our concepts lack: a pass over a finished diff whose goal is less code, restructuring a branch into a series of reviewable commits, and writing a handoff for a capable agent without defensive over-instruction. A fourth prompt (an inline API/docs pass) mostly overlaps `bc-codebase-docs`, `naming-things` and `bc-unslop` and is out of scope.
Done when: the source is filed and ingested; `bc-minimal-solution-ladder` carries the default simplification pass, `bc-finishing-development-branch` the optional commit-series step, `bc-handoff` the tone line; the two discipline changes passed their pressure tests; lint and the gate pass and the concepts are deployed.
Stage: next
Blocked by: nothing
Kind: docs
Source: bc-plan-to-pipeline (grilling with the owner, 2026-12-03)
Planned: bc-plan-to-pipeline 2026-12-03
Dependencies: none new
Ready for agent: yes

## Requirements

Decisions settled in the grill (owner's answers, 2026-12-03):

- **Simplification pass, in `bc-minimal-solution-ladder`.** Runs by default on every finished diff before review; a trivial diff (a few lines; the body states a concrete threshold, tuned by the pressure test) skips it. Its goal is net less code. It removes validation already guaranteed earlier in the code (overdefensive checks), functions made more general than their callers need, one-time helpers, and redundant or low-value tests. "Nothing to simplify" is a valid result and the agent says so. In subagent runs each worker runs it on its own diff before handing off; the integrating session does not run a second pass.
  - Account for `bc-code-review` (its "Findings are not obligations" and guard-labelling clauses) so the pass does not remove what review requires, and for consumers of the ladder in `RELATIONSHIPS.md`, including `bc-pipeline-to-done` and `bc-subagent-driven-development` worker contracts that must name the pass.
- **Commit series, in `bc-finishing-development-branch`.** Optional step, used only before a PR or push someone will review; never for local-only merges. Commits neither tiny nor one large commit, each shipping a reviewable piece of work. Each commit passes the fast checks (typecheck, lint, unit tests) on its own; the full suite runs only on the final tip. No work lost: before rewriting, record the original tip, and prove the restructured tip's tree equals the original tree (`git diff --quiet <orig> <new>`).
- **Tone line, in `bc-handoff` only.** The handoff is written for a capable, trusted agent and skips defensive over-instruction; cite AGENTS.md § Spirit for the reason. Not applied to subagent task packets (they carry hard constraints on purpose).
- **Source.** Mitchell Hashimoto’s four prompts are transcribed verbatim in [Goated Prompts](../../../docs/research/raw/ingested/hashimoto-goated-prompts.md); move it to `ingested/` when the concepts land, and record provenance in each `CONCEPT.md`.
- **Wording.** Adapt blocks from `bc-prompting-agents`; each new rule states its why.
- **Test seams.** Simplification pass: a scenario where a finished diff contains an overdefensive check, a one-time helper and a redundant test, plus a control diff with nothing to simplify (the agent must say so and change nothing). Commit series: a scenario with one large commit before a PR; graded on the git history (each commit passes fast checks, tree equal to the original) and a control with a local-only merge (no restructuring). Graded on artifacts, the baseline blind to the concept, on the model in the private pressure-test file.
- **State model.** None: instruction text only.

## Steps

- [x] **File the source.** Done when the transcription is in `docs/research/raw/` and listed in `index.md`. Out of scope: the fourth (API/docs) prompt's concept changes.
  Review: approved by bc-drain-reviewer 2026-12-03
  Gate: pass scripts/lint.py + work_index.py --check at c120765 2026-12-03
- [x] **Simplification pass.** Blocked by: File the source. Edit `bc-minimal-solution-ladder` body and `CONCEPT.md`, plus consumers found through `RELATIONSHIPS.md`; update `concepts/relationships.json` and regenerate views if edges change. Done when the requirements above are in the body with their why and `python3 scripts/lint.py` passes. Out of scope: changing `bc-code-review`'s own rules.
  Review: approved by bc-drain-reviewer 2026-12-03
  Gate: pass scripts/lint.py + work_index.py --check at c120765 2026-12-03
- [x] **Commit series.** Blocked by: File the source. Edit `bc-finishing-development-branch` body and `CONCEPT.md`. Done when the optional step is in the body with its why and lint passes. Out of scope: merge/PR/discard options already there.
  Review: approved by bc-drain-reviewer 2026-12-03
  Gate: pass scripts/lint.py + work_index.py --check at c120765 2026-12-03
- [x] **Handoff tone line.** Blocked by: File the source. Edit `bc-handoff` body and `CONCEPT.md`. Done when the line is there with its why, lint passes, and a reading check is recorded. Out of scope: task packets in other skills.
  Review: approved by bc-drain-reviewer 2026-12-03
  Gate: pass scripts/lint.py + work_index.py --check at c120765 2026-12-03
- [x] **Pressure tests.** Blocked by: Simplification pass, Commit series. Done when scenarios and results for both are under each concept's `tests/`: each scenario fails on the unchanged text at least once and holds 3/3 on the changed text, controls hold 3/3 on both. Out of scope: tuning other clauses the tests expose (file them).
  Review: approved by bc-drain-reviewer 2026-12-03 (base clauses); tightened wording from the tests reviewed in Deploy and record
  Gate: pass scripts/gate (790 passed, 5 skipped) at cea139a 2026-12-03; lint pass at bb91383
  Review: re-review found one grading mismatch, fixed in bb91383 after owner accepted the narrowed control bar
  Rounds: 2
- [x] **Deploy and record.** Blocked by: Pressure tests, Handoff tone line. Done when status frontmatter, `docs/status.md`, `index.md` and `.bc-agent/log.md` are updated, the source moved to `ingested/`, the gate passes and the change is committed. Out of scope: the release.

## Outcome

Landed on 2026-12-03 (`b40a0d36`). The source was ingested and the simplification pass, optional commit-series step, and trusted handoff tone were adopted in their respective concepts. The recorded gate passed (790 passed, 5 skipped); review verified the tightened pressure-test trigger and the owner accepted the narrowed control rubric. The closing commit records deployment.
