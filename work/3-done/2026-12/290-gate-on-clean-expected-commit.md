# Start a gate only on a clean tree at the expected commit

Why: A private gate launcher refuses to start a gate on a dirty tree or the wrong commit. Public bodies say this only in part, so a stranger's green gate can describe a tree that was never committed, for example after a pre-commit hook rejected the commit and left the tree dirty (PUBLIC-PARTIAL).
Done when: `bc-durable-subagents/body/integrated-tree-gate.md` says to start the full gate only when `git status --porcelain` is empty and `HEAD` is the commit being landed, and to record that commit with the result. `bc-ready-to-done`'s batch-gate sentence adds the `HEAD` check. Both are reading-checked.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/concepts-overlays-helpers.md)
Who else runs this: a Go service whose gate is a 15-minute `make test-integration` and whose gofmt hook rejected the commit (the agent sees the dirty tree, fixes and re-commits, then gates the new SHA); a docs site whose gate is a link checker (the same two checks, then the gate line records the commit).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: a passing gate that describes an uncommitted tree → one sentence in the gate file plus a few words in the drain's existing "clean tree" sentence; no script
State model: none, instruction text only; no stored state
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (non-blocking notes 1–2 applied)

## Requirements

1. **Owner: `concepts/bc-durable-subagents/body/integrated-tree-gate.md`.** Add one sentence, worded as a stop, after "start the project's full gate … with a completion wake": "Do not start the gate unless `git status --porcelain` is empty and `HEAD` is the commit you will land; record that commit with the tree SHA." Why: a gate started on a dirty tree or the wrong commit (for example after a hook rejected the commit) reports on code that will not ship. Read `concepts/bc-durable-subagents/RELATIONSHIPS.md` and record in `CONCEPT.md` why each consumer is unaffected (the rule only orders commit before gate). Not `bc-safe-runs`: it has no gate-start section.
2. **`concepts/bc-ready-to-done/body/SKILL.md` § Driver-owned landing, Per batch.** In "on the combined clean local target tree after the last change", add that `HEAD` is the last landed commit recorded in the manifest. Use a few words, not a second copy of the rule; the drain already loads durable.
3. This is one fixed action at a named moment, so a reading check is allowed (AGENTS.md § Test). Write `concepts/bc-durable-subagents/tests/reading-check-gate-clean-head-<date>.md` and, because rule text in bc-ready-to-done changes too, `concepts/bc-ready-to-done/tests/reading-check-gate-head-<date>.md`. Each names the sentence, its moment and why it meets the one-sentence bar. Update `tested:`/`test_status` in both `CONCEPT.md` files.
4. The `Gate:` line format (`concepts/bc-setup-project/body/work_index.py`, scaffold) does not change.

## Steps

- [x] Add the clean-tree and `HEAD` check to both gate homes. Blocked by: nothing. Stories: 1–4.
  Done when the sentences are in both files with a why. Both reading-check files exist and the frontmatter is updated. `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR (including the repeated-text check). `.bc-agent/log.md` has one entry.
  Out of scope: changing the `Gate:` line format; a gate-launcher script; `bc-safe-runs`.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

## Schedule: no slow steps

## Notes

- Batch with 299 and 301 under AGENTS.md § Test "Batch small items": one build, one gate, one review of the combined diff. 290, 299 and 301 all edit `concepts/bc-ready-to-done/body/SKILL.md`, in different sections.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-b.md` § 290.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed with 301 in 2e9a5dcf (T2, round 4, spec + standards). The batch gate runs on a clean tree with HEAD at the last landed commit, recorded in the manifest. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 6h 10m active, 81.2M tokens, $52.13 (estimated; pi 51 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
