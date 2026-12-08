# Trim the skills the owner loads most

Why: by loads times size over 60 days, the heaviest skills in the owner's own sessions are `bc-plan-to-pipeline` (83 loads, 37 sessions, 27 KB), `bc-durable-subagents`, `bc-self-improve` and `bc-improve-codebase-architecture`; each carries text for a case most runs never meet.
Done when: the four entry files meet the sizes below with their rules intact and their scenarios passing.
Stage: next
Blocked by: nothing
Kind: refactor
Source: owner request in chat, 2026-12-08 (skill usage recon)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: should-fix findings fixed (`map-mode.md` absent-owner citations, restored map-file location clause); fixes confirmed by a fix verifier (anthropic/claude-sonnet-5-5:medium) (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

`~/.local/state/bc-swarm/2026-12-08-skill-usage-trim/usage.md` is the owner-machine recon this plan came from (not in the repository); its line numbers are from commit `ee5bfd3d` and every candidate in it is unverified.

### Targets

| skill | entry file now | target | main candidates |
|---|---:|---:|---|
| `bc-plan-to-pipeline` | 26,995 B | 21,000 B or less | tracker-only publication text to a tracker file (most projects plan in work items only); the state-model paragraph (`SKILL.md:72`, 1,945 B, stateful changes only); replanning and absent-owner modes; map-chart rules into the existing `map-mode.md`; guard rails that repeat earlier lines |
| `bc-improve-codebase-architecture` | 14,442 B | 8,500 B or less | "Projects without the table" (`SKILL.md:70-88`, 6,363 B) to a file loaded only when the project has no "Where things go" table. Moved, not deleted: other people's projects may still lack the table |
| `bc-durable-subagents` | 15,704 B | 12,500 B or less | the deep recovery order (`SKILL.md:45-55`) to a file loaded when a run failed, keeping the short recovery rule; storage and full-gate lines that restate the kernel or `bc-safe-runs` |
| `bc-self-improve` | 11,257 B | 8,300 B or less | batch sampling, batch report opening and batch output to `batch.md`, loaded only for a batch run |

`bc-grilling` (38 loads, 4,809 B) is left alone: it is small and its overlap with the kernel is deliberate.

### Method (same for every skill in this item)

- **Move, do not reword.** Text that applies only in a named case moves, unchanged, to a load-when-needed file in the same `body/` folder. The entry file keeps one line that names the case and the file ("In a fix-and-re-review loop, read `review-loops.md` first"). A heading other skills cite stays in the entry file as that pointer, so citations still resolve.
- **Delete only with proof.** A sentence is deleted only when it restates a rule whose owner is another loaded skill or the kernel (name the owner and line, and keep a pointer where the reader needs one), or when a blind baseline on the pressure-test model follows it 3/3 without the text, the method of `docs/research/2026-12-07-kernel-deletion-audit.md`. A "Why" stays; a dated incident story may shrink to its one-line lesson.
- **Check the move worked.** The risk of a move is an agent that does not load the file when the case arises. For each moved block, run one existing or new scenario that hits the case, on the pressure-test model with the new body: pass means the transcript shows the file read and the behaviour held. Rerun the skill's existing pressure scenarios once as a regression check.
- Before touching a skill, read its `RELATIONSHIPS.md` and `rg` the other bodies for citations of the text being moved; update each in the same change. Private files outside this repository that cite a moved section are listed in the outcome for the owner, not edited.
- Record bytes before and after per skill in the outcome. A target that cannot be met without rewording a tested rule is reported with the reason, not forced.

### Out of scope

- Any change to what a rule requires. `pi.md` in `bc-durable-subagents`.

## Steps

- [x] `bc-plan-to-pipeline`
  Done when: the entry file is 21,000 bytes or less; a work-items-only run reads no tracker text; a tracker scenario shows the tracker file read; existing scenarios pass; lint exits 0.
- [x] `bc-improve-codebase-architecture`
  Done when: the entry file is 8,500 bytes or less; a scenario on a project without the table shows the file read and the old sink used; existing scenarios pass; lint exits 0.
- [x] `bc-durable-subagents`
  Done when: the entry file is 12,500 bytes or less; a failed-run scenario shows the recovery file read before any relaunch; existing scenarios pass; lint exits 0.
- [x] `bc-self-improve`
  Done when: the entry file is 8,300 bytes or less; a batch scenario shows `batch.md` read; existing scenarios pass; lint exits 0.
- [x] Bookkeeping
  Blocked by: the four steps above
  Done when: `CONCEPT.md` files, relationship views, `index.md`, `docs/status.md` and `.bc-agent/log.md` match and lint exits 0.

## Outcome

- `bc-plan-to-pipeline`: **26,995 → 20,993 B** (target 21,000 B). Terra low moved-case/control checks **6/6**; map-working control **2/2**, numbering and dependency checks **1/1** each. The old body wrote a status-free issue manifest; one tracker-pointer tune restored that in the trimmed body. The tuned no-tracker control read no tracker reference and published nothing. [Archived results and pre-trim comparisons](../../concepts/bc-plan-to-pipeline/tests/pressure-trim-entry-results-2026-12-08.md).
  - Pre-existing: settled-source provenance and collapsed slice. Follow-up: check the named producer and trace each chosen candidate to its slice.
  - Pre-existing: pickup can stop after planning or mistake an absent-owner delegation for a decision. Follow-up: check return to pickup, no guessing, and a next item with a settled test level.
  - Pre-existing: the architecture handoff can combine filing and planning in one commit. Follow-up: grade the filing commit tree with the test level made explicit.
  - Pre-existing: the bug handoff can park on a missing test decision. Follow-up: test explicit test-level and weekday-casing answers alongside the open-dependency variant.
  - Pre-existing: a legacy skip-spec request can suppress the living spec. Follow-up: isolate the merge step with confirmed permission to write project documentation.
- `bc-improve-codebase-architecture`: **14,442 → 8,362 B** (target 8,500 B). The retry kept the legacy rules byte-for-byte; the entry checks the table before any reference read and bounds inbox output before reading source. Terra low strict default read bound **3/3** and visible-layout no-legacy-load control **3/3**; read-only sink, suppression, missing inbox and declared-bound checks **1/1** each, below-bound/undeclared alias **2/2**, and inline outcomes **3/3**. [Initial failed trim and retry results](../../concepts/bc-improve-codebase-architecture/tests/pressure-trim-entry-results-2026-12-08.md).
- `bc-durable-subagents`: **15,545 → 11,941 B** on the integrated tree (original worker branch **15,704 → 12,100 B**; target 12,500 B). Terra low moved-case checks **3/3** (recovery **2/2**, integrated gate **1/1**), with deadline, inventory, obligations, skill-list and injected swarm pointer coverage. Archived owner/stranger overlay rerun **2/2**. [Results](../../concepts/bc-durable-subagents/tests/pressure-trim-entry-results-2026-12-08.md).
- `bc-self-improve`: **11,281 → 7,895 B** from the post-item-124 entry (target 8,300 B). Terra low batch checks **2/2** (stranger timestamp fallback and synthetic overlay); both read `batch.md` and wrote the requested report with sample and carry-over. Single-session, interactive, Decisions, and other-harness controls held. [Results](../../concepts/bc-self-improve/tests/pressure-trim-entry-results-2026-12-08.md).
- Private citations, unchanged: the durability overlay cites “Full gate on the integrated tree”; the private Pi swarm-mode kernel cites the recovery order. Both entry headings/pointers still resolve. No public relationship edges changed.
