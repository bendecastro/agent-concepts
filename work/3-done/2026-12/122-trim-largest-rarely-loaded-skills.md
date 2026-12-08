# Trim the largest skills that are rarely loaded

Why: `bc-pipeline-to-done` (33.8 KB), `bc-setup-project` (33.4 KB) and `bc-seo` (26.1 KB) are the largest entry files in the workspace; each was loaded about three times in 60 days, so the saving is small, but every load is heavy and a stranger reads these first.
Done when: the three entry files meet the sizes below with their rules intact and their scenarios passing.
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

Do this after `120-trim-role-default-skills` and `121-trim-most-loaded-skills`: it saves least. Do `bc-pipeline-to-done` only when `116-driver-skips-built-by-headers` and `119-ideas-review-reminder` are not being built, because they edit the same file.

### Targets

| skill | entry file now | target | main candidates |
|---|---:|---:|---|
| `bc-pipeline-to-done` | 33,812 B | 26,000 B or less | "Resuming an interrupted run" (`SKILL.md:75-92`) and the optional architecture observation (`SKILL.md:182-191`) to files loaded in those cases; publishing-target steps that re-explain the publish check |
| `bc-setup-project` | 33,413 B | 25,500 B or less | "Migrate an existing project" (`SKILL.md:198-221`, 4,907 B) to a file loaded for the older layout; the long scaffold description that repeats what the script prints |
| `bc-seo` | 26,126 B | 13,500 B or less | the playbooks (`SKILL.md:211-427`, 13,283 B: local, adult, WordPress, GEO) to one file each, loaded by topic |

`bc-wiki-maintain` (23.5 KB), `bc-teach` (20.0 KB) and `bc-prompting-agents` (18.5 KB) are not in this item: the recon found no clear case-only block in the first two, and the third is a reference whose repetition of kernel clauses is deliberate.

### Method (same for every skill in this item)

- **Move, do not reword.** Text that applies only in a named case moves, unchanged, to a load-when-needed file in the same `body/` folder. The entry file keeps one line that names the case and the file ("In a fix-and-re-review loop, read `review-loops.md` first"). A heading other skills cite stays in the entry file as that pointer, so citations still resolve.
- **Delete only with proof.** A sentence is deleted only when it restates a rule whose owner is another loaded skill or the kernel (name the owner and line, and keep a pointer where the reader needs one), or when a blind baseline on the pressure-test model follows it 3/3 without the text, the method of `docs/research/2026-12-07-kernel-deletion-audit.md`. A "Why" stays; a dated incident story may shrink to its one-line lesson.
- **Check the move worked.** The risk of a move is an agent that does not load the file when the case arises. For each moved block, run one existing or new scenario that hits the case, on the pressure-test model with the new body: pass means the transcript shows the file read and the behaviour held. Rerun the skill's existing pressure scenarios once as a regression check.
- Before touching a skill, read its `RELATIONSHIPS.md` and `rg` the other bodies for citations of the text being moved; update each in the same change. Private files outside this repository that cite a moved section are listed in the outcome for the owner, not edited.
- Record bytes before and after per skill in the outcome. A target that cannot be met without rewording a tested rule is reported with the reason, not forced.

### Out of scope

- Any change to what a rule requires.

## Steps

- [x] `bc-seo`: playbooks to per-topic files
  Done when: the entry file is 13,500 bytes or less; a scenario on one playbook topic shows only that file read; existing scenarios pass; lint exits 0.
- [x] `bc-setup-project`: migration to its own file
  Done when: the entry file is 25,500 bytes or less; a scenario on an older-layout project shows the file read; a fresh-project scenario reads none of it; lint exits 0.
- [x] `bc-pipeline-to-done`: resume and observation to their own files
  Done when: the entry file is 26,000 bytes or less; an interrupted-run scenario (dry run) shows the resume file read; existing dry-run scenarios pass; lint exits 0.
- [x] Bookkeeping
  Blocked by: the three steps above
  Done when: `CONCEPT.md` files, relationship views, `index.md`, `docs/status.md` and `.bc-agent/log.md` match and lint exits 0.

## Outcome

- `bc-seo`: 26,126 → 13,417 bytes. Moved all 11 playbooks without changing their rules. Terra low: 11/11 single-topic routes pass; existing scenarios 3/5 pass, 2/5 partial. The spam and image refusals held, but the stated-rationale criteria were unmet in both the trimmed and original arms. Owner accepted parity on 2026-12-08 (the trim moved text only); the missing rationale is filed as `126-seo-refusals-skip-their-reason`. See [scenario verdicts](../../concepts/bc-seo/tests/pressure-trim-results-2026-12-08.md).
- `bc-setup-project`: 33,413 → 24,829 bytes. Terra low: 4/4 moved-case checks pass. Clean and dirty earlier-layout fixtures read the migration reference; the fresh fixture read scaffold output only; the existing ops fixture used the validation reference and ran its local gate. The approved migration was a separate continuation. See [scenario verdicts and regression limitations](../../concepts/bc-setup-project/tests/pressure-trim-results-2026-12-08.md).
- `bc-pipeline-to-done`: 33,997 → 25,537 bytes. Moved publishing preflight, interrupted-run recovery and post-landing observation/follow-up filing without changing their rules. The item 119 ideas-reminder sentence is unchanged. Terra low read all three references in their cases; the item 116 landing replay read none and kept all four landing fields. See [scenario verdicts](../../concepts/bc-pipeline-to-done/tests/pressure-trim-results-2026-12-08.md).
- Private citations to moved sections: none found in the checked private concepts, overlays, project notes, or configured copied-skill source checkout. No private files were edited.

