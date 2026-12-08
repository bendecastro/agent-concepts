# Trim the skills every worker and reviewer loads

Why: these four skills are the ones subagents open most on the owner's setup: a role's default skills reach a child as a short list (name, description, path), and the child reads the file when the task fits; over 60 days reviewers opened `bc-code-review` (23.6 KB) in about 42% of launches that carried the list and workers opened `bc-tdd` (18 KB) in about 15 to 20%. Each read costs the whole entry file, and the 2026-12-07 deletion audit covered only the kernel and one part of `bc-code-review`. (An earlier version of this line said about 44 KB was given to every launch; a second recon, `~/.local/state/bc-swarm/2026-12-08-role-defaults/defaults.md` on the owner's machine, showed the text is not injected.)
Done when: `bc-code-review` and `bc-tdd` entry files meet the sizes below with their rules intact and their scenarios passing, and `bc-minimal-solution-ladder` and `bc-codebase-docs` have been read against the method with the saving, or the finding that nothing can go, recorded.
Stage: next
Blocked by: nothing
Kind: refactor
Source: owner request in chat, 2026-12-08 (skill usage recon)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: pass, nits only (fixed in the review-fix round) (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

`~/.local/state/bc-swarm/2026-12-08-skill-usage-trim/usage.md` is the owner-machine recon this plan came from (not in the repository); its line numbers are from commit `ee5bfd3d` and every candidate in it is unverified.

### Targets

| skill | entry file now | target | main candidates |
|---|---:|---:|---|
| `bc-code-review` | 23,596 B | 16,500 B or less | "Re-review scope and fixer limits" and the stop rule (`SKILL.md:109-139`, 7,988 B) to `review-loops.md`, needed only in a fix-and-re-review loop; storage lines restating `bc-safe-runs`; the test-levels paragraph restating `bc-tdd` |
| `bc-tdd` | 18,104 B | 15,500 B or less | "Anti-pattern" sections (`SKILL.md:84-116`, 2,481 B) overlapping the linked `mocking.md` and `tests.md`; Level 3 text to `formal.md`; storage lines |
| `bc-minimal-solution-ladder` | 8,390 B | set after reading | no candidate known; "Intensity" and "Output" are the first places to look |
| `bc-codebase-docs` | 7,715 B | set after reading | no candidate known |

Keep as they are unless a baseline says otherwise: the `bc-tdd` rationalizations table and "Tests that lie", and the `bc-code-review` Standards smell list.

### Method (same for every skill in this item)

- **Move, do not reword.** Text that applies only in a named case moves, unchanged, to a load-when-needed file in the same `body/` folder. The entry file keeps one line that names the case and the file ("In a fix-and-re-review loop, read `review-loops.md` first"). A heading other skills cite stays in the entry file as that pointer, so citations still resolve.
- **Delete only with proof.** A sentence is deleted only when it restates a rule whose owner is another loaded skill or the kernel (name the owner and line, and keep a pointer where the reader needs one), or when a blind baseline on the pressure-test model follows it 3/3 without the text, the method of `docs/research/2026-12-07-kernel-deletion-audit.md`. A "Why" stays; a dated incident story may shrink to its one-line lesson.
- **Check the move worked.** The risk of a move is an agent that does not load the file when the case arises. For each moved block, run one existing or new scenario that hits the case, on the pressure-test model with the new body: pass means the transcript shows the file read and the behaviour held. Rerun the skill's existing pressure scenarios once as a regression check.
- Before touching a skill, read its `RELATIONSHIPS.md` and `rg` the other bodies for citations of the text being moved; update each in the same change. Private files outside this repository that cite a moved section are listed in the outcome for the owner, not edited.
- Record bytes before and after per skill in the outcome. A target that cannot be met without rewording a tested rule is reported with the reason, not forced.

### Out of scope

- Which skills each role loads by default: that is the owner's private settings, raised with the owner separately.
- Any change to what a rule requires.

## Steps

- [x] `bc-code-review`: move the loop contracts to `review-loops.md`, remove proven restatements
  Done when: the entry file is 16,500 bytes or less; a re-review scenario shows the file read and the stop rule held; existing scenarios pass; citations in other bodies resolve; lint exits 0.
- [x] `bc-tdd`: fold the overlap into the linked files
  Done when: the entry file is 15,500 bytes or less; no rule exists in fewer places than before; existing scenarios pass; lint exits 0.
- [x] `bc-minimal-solution-ladder` and `bc-codebase-docs`: read against the method, trim what it allows
  Done when: each has either a smaller entry file with passing scenarios or a recorded finding that nothing can go, with bytes before and after.
- [x] Bookkeeping
  Blocked by: the three steps above
  Done when: `CONCEPT.md` files, relationship views, `index.md`, `docs/status.md` and `.bc-agent/log.md` match and lint exits 0.

## Outcome


- `bc-codebase-docs`: 7,715 → 7,601 B (−114 B). Shortened the live-status incident to its lesson; rule and exception unchanged. Terra low: 8/8 with, blind check 7 failed (0/1). See [trim regression](../../concepts/bc-codebase-docs/tests/pressure-trim-results-2026-12-08.md).
- `bc-minimal-solution-ladder`: 8,390 → 7,355 B (−1,035 B). Moved the finished-diff pass verbatim to `simplification.md`; the entry keeps `Simplification pass` and the explicit handoff trigger. `Output` and `Intensity` apply in the default case and stayed. Terra low: 10/10 main checks; 3/3 pressure and 3/3 already-minimal control read the new file and held, blind pressure 0/3. See [trim regression](../../concepts/bc-minimal-solution-ladder/tests/pressure-trim-results-2026-12-08.md).
- `bc-tdd`: 18,104 → 15,411 B (−2,693 B). Moved three anti-pattern blocks and Level 3 detail unchanged into `tests.md`, `mocking.md`, `refactoring.md` and `formal.md`; kept their entry pointers, the Test levels block, Tests that lie, the rationalizations table, and the storage fallback. Terra low: 17/17 existing scored cases, all four moved files read in their triggering cases; extra active-proof probe 1/1. See [trim regression](../../concepts/bc-tdd/tests/pressure-trim-results-2026-12-08.md).
- Citations: the ladder entry retains `Simplification pass` for `bc-pipeline-to-done` and `bc-subagent-driven-development`; `bc-tdd` keeps the cited entry headings and the `formal.md` owner. No relationship edges changed. Private citation left untouched: the recon `~/.local/state/bc-swarm/2026-12-08-skill-usage-trim/usage.md` lines 300–301 cite the original `bc-tdd` anti-pattern and Level 3 line ranges at its stated snapshot. No other private section citations found.
- `bc-code-review`: 23,864 → 16,203 B (−7,661 B) on the current tree. Moved both loop sections unchanged, retained their cited headings and all item 124 wording; no sentence removed. The storage fallback applies without the module; the Test levels paragraph defines review findings, not the builder’s rules. Terra low: 12 scored loop sessions read the reference and held; ordinary reviews did not load it, including item 124’s Go PR (3/3 criteria). See [trim regression](../../concepts/bc-code-review/tests/pressure-trim-results-2026-12-08.md).
- Review citations: `bc-pipeline-to-done` and `bc-subagent-driven-development` still resolve to the entry headings and their reference pointers. Repointed two relationship sources, without changing any edge’s trigger or contract. Private citations left untouched: the swarm-mode kernel’s Review loops reference still resolves; the usage recon’s old byte and line ranges describe its historical snapshot.
