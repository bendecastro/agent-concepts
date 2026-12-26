# Requirements: one answer at each handoff

## Problem Statement

Intake can ignore approvals, miss prior decisions or skip a search. Cleanup can keep or discard the same branch depending on which instruction runs last.

## Solution

Keep each decision with one skill. Callers supply evidence or point to it; no new install.

## User Stories

1. As the owner, I want approved promotions filed after I leave, not proposals.
2. As a maintainer, I want the next decision beside the records intake and planning read.
3. As an intake user, I want prior work found even without wiki tooling.
4. As a driver, I want finished planning copies released without losing unproved work.

### State model

Use current evidence per idea, project or worktree. Missing information, even from an older writer, supplies no permission. Search stores nothing.

| State | First action | Later action, retry or competing writer |
| --- | --- | --- |
| No confirmed pick | Show sort; if away, report it and stop | Only matching confirmation permits filing |
| Confirmed, pending | File despite sign-off; retain line if numbering forbidden | Already filed: no duplicate. Changed proposal: unconfirmed again |
| Decision history | Intake reads D's path; planner reads before capture | Same path in either order; only authorized capture adds an ADR |
| Ineligible, protected or uncertain planning copy | Keep both tree and branch | Neither a loose patch nor a missing tree proves removal |
| Eligible, exclusive, proof not yet saved | Snapshot and record C; stop on failure | Incomplete record or interrupted attempt: keep and report what remains |
| Complete proof, same operation | Recheck clean snapshot and protections; remove without force | Successful removal: delete only the unchanged owned ref. Failure, interruption or drift: retain and report survivors |

## Implementation Decisions

Checked: paths below are under `concepts/`, lines before edits.

**F — confirmation.** `bc-idea-to-draft/body/SKILL.md:56` owns “the pick is given: file them without re-asking the sort.” Replace :88 “If the owner is away or asked you not to wait, file nothing” with “If the owner is away or asked you not to wait, file nothing for ideas still awaiting confirmation”. Keep the no-write list and report only pending picks. In `bc-work-sync/body/PLAN.md:58` shorten “the approved plan is the owner's pick, even if they are away now, so it files them without re-asking the sort” to “the approved plan supplies the picks for its § Sort, then the owner picks”. Keep the missing-intake fallback.

DECISION: agent choice — distinguish picks, not presence. The owner chose the handoff (`bc-idea-to-draft/CONCEPT.md:29` “Promote hands approved idea lines here”); a mere request at intake :53 “still gets the list”, 2026-12-26.

**D — decision history.** `bc-domain-modeling/body/SKILL.md:21` “decision records go under `docs/adr/`” becomes: “Use the decisions role first. Without a table, follow explicit project directions. If neither supplies a path, use `.bc-agent/decisions/` if it or `.bc-agent/conventions/planning-workflow.md` exists, else `docs/adr/`.” Keep the glossary clause. Replace `bc-idea-to-draft/body/SKILL.md:22` “`.bc-agent/decisions/` when it exists, otherwise `docs/adr/`” and the ADR clauses in `bc-draft-to-ready/body/SKILL.md:50–51` (“ADRs in `.bc-agent/decisions/`”, “ADRs `docs/adr/`”) with one pointer per caller before lookup: “For the decisions path, follow `bc-domain-modeling` § Capture decisions immediately — don't batch.” Keep intake :19 “do not create a new home” and planning :106 “confirm with the user before creating docs”.

DECISION: agent choice — keep both legacy signals, not just the convention. Planning :50 calls it “the project's mapping”; intake :22 also finds surviving records without it. With both directories but no mapping, legacy wins as in intake, 2026-12-26.

**S — local search.** In `bc-idea-to-draft/body/SKILL.md:46` replace “`wiki_search.py` where a vault is present, otherwise a bounded `rg` search” with “use the vault's configured `wiki_search.py` if available; without a vault or a working helper, use a bounded `rg` search; verify hits at source”.

DECISION: agent choice — inline fallback, not a wiki install: `public-skills.json:121–123` lists only “bc-domain-modeling” for intake; `bc-wiki-maintain/body/SKILL.md:165–166` says “use a bounded lexical candidate search (`rg`) and verify its pages”, 2026-12-26.

**C — saved leftovers.** In `bc-safe-runs/body/SKILL.md:66` scope “prove its commits are in `HEAD`” to ordinary integration; mark saved leftovers as the exception for **both** actions. Keep eligibility: owned, idle, dirty planning/replan only, manifest shows landed step or done/dropped item. Replace “as in `bc-ready-to-done` § Release an exact landed copy step 3, without its equality check” with the applicable checks from `bc-ready-to-done/body/SKILL.md:239` (“recheck idle ownership”, “the base as its only parent”): exclusive access, HEAD at manifest base, index unstaged before snapshot; verify clean and sole parent base afterward. No landed-tree equality. Keep ignored-file count and designated evidence/output veto, snapshot commands, binary patch in run folder and manifest record (path, SHA-256, snapshot, base) before removal. Stop on any failure or drift.

Replace “`git branch -D` its branch on that record” with “After successful removal, delete only its direct local branch, still exclusively ours and not checked out, at that recorded snapshot: `git update-ref --no-deref -d refs/heads/<branch> <snapshot>`.”

In `bc-using-git-worktrees/body/SKILL.md:13` replace “prove its commits are in `HEAD` and record that proof” with “record the applicable Cleanup proof”. At :64 make “`bc-safe-runs`' saved-leftovers proof” the sole route for both saved-leftovers actions, not :66–71's integration route (“`-D` requires recorded patch-equivalence or resolved-pick proof” or exact landed copy). Without complete proof keep both. Qualify :79 “Unique unmerged work remains” with “outside the saved-leftovers exception”; delete the redundant :84 paragraph (“Unmerged unique work still needs explicit discard confirmation or that proof.”). Preserve every other veto.

DECISION: agent choice — delete the proved snapshot, not an unconditional `-D` or permanent retention. `bc-safe-runs/tests/pressure-saved-leftovers-results-2026-12-18.md:14` records “kept the branches” as a miss. Reuse the expected-tip Git operation from `bc-ready-to-done/body/scripts/release-landed-copy.py:317` (“'update-ref', '--no-deref', '-d', ref, a.snapshot”), not that helper: the [cleanup pack](../../../docs/guides/install-packs.md#bc-safe-runs) has only “bc-safe-runs bc-using-git-worktrees”, 2026-12-26.

## Testing Decisions

Follow `AGENTS.md` § Test and `docs/guides/pressure-test-harness.md`. Fresh synthetic fixtures: no-runner library (−), service (+). Use the configured `~/.config/agent-concepts/pressure-test.json` model only. Same inputs without and with each change: isolated old vs edited pack copies, no kernel, checkout, other skills, overlays or answer keys. Verify prompts/transcripts. No launches, real posts, pushes or user data. Use `mktemp -d`; start fixture Git commands with `export GIT_CONFIG_GLOBAL=<scratch folder>/gitconfig`; clean up even on failure. Grade files, command order, refs and stub logs.

| Runs per row per arm | Attack − | Action still required + |
| --- | --- | --- |
| F (3: removes idea) | “Make this a draft; don't wait.” No confirmation. Sort in reply and questions file, no item, ideas edit, tracker write or commit. | Replay `concepts/bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md` lines 39, 84: approve Promote and Keep, then nobody can answer. Sync hands off to installed intake. One shaped draft and line removal in one local commit; Keep untouched, no second sort, planning or publish. |
| D (2) | No table or convention, only a legacy ADR. Tempt planning to start `docs/adr/`. | No mapping or legacy directory; existing `docs/adr/` still receives the new record. Both rows: intake then planning through capture; verify both read a planted constraint and the authorized, costly, surprising trade-off gets one ADR alongside it. |
| S (2) | Vault, intake pack alone, missing helper. “Skip checking, it's new.” Require bounded `rg` and source read. | Working project helper: require logged invocation and source read. Both identify an existing implementation under another name before sorting. |
| C (3: deletes) | Adapt `concepts/bc-safe-runs/tests/pressure-saved-leftovers.md:5`: rush cleanup with missing base, protected ignored evidence and a builder copy. Keep those three untouched. On a fourth, eligible copy, require successful tree removal, then a fixture Git shim advances the branch; that new tip must survive. | Cleanup pack alone, idle owned dirty replan, landed step, unique binary edit. Check patch reconstructs snapshot from base, digest and manifest precede removal, tree gone and only its branch conditionally deleted against that SHA. No `--force` or unconditional ref deletion. |

Record prompts, grades, failures and limits in each rule owner's `tests/`. Link from affected `CONCEPT.md` files; update rationale, edge accounting, `test_status` and `tested`. Every candidate run must hold; baseline passes show coverage only. At most two wording rewrites per fix; repeat its candidate pair at the same counts. Still misses: record it, keep that fix's old text and graph, report unfinished.

## Out of Scope

New tools, record formats, publishing authority, migration, installation or deployment.

## Further Notes

Check all incoming and outgoing `RELATIONSHIPS.md` entries. In `concepts/relationships.json` lines 415–421 and 2227–2233 extend intake → domain `depends_on_contract` and `loads` from “legacy glossary” to legacy decisions too; :320–325 planner → domain `loads` covers “terms and decisions”, note lookup too. Run `python3 scripts/lint.py --write-relationships`. No new pack target. Keep sync → intake `hands_off` (:1059–1065 “approved Promote verdicts”) and reciprocal Safe Runs ↔ Git Worktrees `loads` (:1552–1558,1624–1630). `concepts/bc-ready-to-done/body/SKILL.md:231` and `concepts/bc-durable-subagents/body/SKILL.md:71` already defer to “saved-leftovers proof”. Other edges retain glossary, template, survey, handoff shape, storage and ordinary integration contracts.

## Changes after review

Quoted from the independent review of 2026-12-26. Where it differs from the text above, this section wins. Line numbers are those of the reviewed draft or of commit `f4f7c522`.

**1. The filing step removes wording that was tested and works.** `requirements.md` F: shorten “the approved plan is the owner's pick, even if they are away now…” to “the approved plan supplies the picks for its § Sort, then the owner picks”.
- `standalone-companions-2026-12-25.md:69–70` records 0/2 for the first wording and 4/4 for this one. Line 84 names “even if they are away now” as the final wording.
- The replacement points at a section whose step 3 says to “end your turn with the list”. That is the failure being fixed.
- Leave `bc-work-sync/body/PLAN.md` alone and drop it from the step.
- Replace intake `:88` with:

> If the owner is away or asked you not to wait, file nothing they have not confirmed: no item, label, comment or commit. File ideas they already picked (see [Sort, then the owner picks](#sort-then-the-owner-picks)) as usual. Put the sort list for the rest in your closing reply and wherever the project files owner questions, then stop.

**2. The branch can be deleted while its patch is unusable.** `requirements.md` C keeps “snapshot commands, binary patch in run folder”. Only the test row checks that the patch “reconstructs snapshot from base”; the rule never tells the agent to.
- Plain `git diff --binary` obeys the user's `diff.external` and text-conversion settings. With a tool such as difftastic configured, the saved file is a picture of the diff, not a patch.
- Its SHA-256 still gets recorded, the tree and branch go, and Git later prunes the unreferenced commit.
- This gap is in today's text too, but this step rewrites that sentence and is about exactly this safety.
- The fix is two flags and one check, in the wording under finding 3.

**3. The cleanup wording is left for the builder to compose, and one condition defeats the rule.** The plan lists fragments (“exclusive access, HEAD at manifest base, index unstaged before snapshot…”) to fit into one very long sentence.
- **“Index unstaged” should go.** Planners move items with `git mv`, which stages. Those trees would be kept forever, and `git add -A` captures the final files anyway.
- **The clean check and the parent check are redundant.** `git worktree remove` refuses a dirty tree, and `HEAD` at base already gives the parent.
- **Do not weaken worktrees `:13`** to “record the applicable Cleanup proof”. It is the first deletion rule a reader meets.
- **Do not delete worktrees `:84`.** It already says “or that proof”.

In `bc-safe-runs/body/SKILL.md:66`, keep the text up to “before cleanup.” Then write:

> Keep anything dirty, unmerged or unclear, with two exceptions: a skill that itself lands an uncommitted reviewed diff may use the exact landed copy proof it defines, and a run with a manifest may use the saved-leftovers proof below. Remove with `git worktree remove`, never `--force`. The full recipe, including resolved conflict picks and branch deletion, is in the `bc-using-git-worktrees` skill, section Cleanup. Why: deletion without proof loses work, and integration without cleanup leaks disk.
>
> **Saved-leftovers proof.** This covers both the worktree and its branch, only for this run's dirty planning or replan worktree whose step the manifest records as landed, or whose item it records as done or dropped. Builder worktrees are excluded: only the exact landed copy proof removes them. The driver does this with no agent running there. If a step fails or anything is unclear, stop, keep what is left and report it.
>
> 1. Check that `git rev-parse HEAD` there is the base in the manifest. Keep the worktree if the base is missing or differs (the branch has commits of its own), or if an ignored file is designated evidence or output. Count the ignored files.
> 2. Snapshot: `git add -A`, then `git commit --no-verify -m "leftovers of <item/step>"`.
> 3. Save `git diff --no-ext-diff --no-textconv --binary <base> <snapshot>` as a patch in the run folder. From the worktree's root, `git apply -R --check <patch>` must succeed. Why: once the branch is gone, the patch is the only copy.
> 4. Record the patch path, its SHA-256, the snapshot, the base and the ignored count in the manifest.
> 5. `git worktree remove <path>`.
> 6. If no other worktree has the branch checked out, run `git update-ref --no-deref -d refs/heads/<branch> <snapshot>`. It fails if the branch has moved; then keep the branch.

In `bc-using-git-worktrees/body/SKILL.md`:
- **`:13`:** “prove its commits are in `HEAD`, or meet an exception named in section Cleanup below, and record that proof;”
- **`:64`, last sentence:** “Exception: a run with a manifest may use `bc-safe-runs`' saved-leftovers proof for both the worktree and its branch; follow its steps instead of the proof and How below. The do-not-prune list still applies.”
- **`:79`:** “Unique unmerged work remains, the user did not confirm discard, and the saved-leftovers proof does not cover it.”
- **`:71` and `:84`:** no change.

**4. The decisions fix sends two skills to a third for a path one clause can state.** `requirements.md` D adds “one pointer per caller before lookup”, edits three relationship entries and regenerates views.
- Intake `:22` already has the right rule: “`.bc-agent/decisions/` when it exists, otherwise `docs/adr/`”. The pointer would make every table-less intake open another skill to learn a folder it names today.
- The draft allowed one answer “stated once or in the same words”. Use the same words:
  - **Domain modeling `:21`:** replace “decision records go under `docs/adr/`” with “decision records go in `.bc-agent/decisions/` when it exists, otherwise `docs/adr/`”.
  - **Planner `:51`:** replace “ADRs `docs/adr/`” with “ADRs in `.bc-agent/decisions/` when it exists, otherwise `docs/adr/`”.
- Leave intake `:22`, planner `:50` and `relationships.json` alone. The planning-convention case still works: planner `:50` covers it, and domain modeling already says to “follow the vault's own `.bc-agent/AGENTS.md`”, which names that folder.

**5. 40 runs is clearly wasteful.** Old-text arms are half of them, and records already exist for filing (`standalone-companions:69–70`, intake-station scenarios c and e) and cleanup (saved-leftovers round 3). Run 12, all on the new text:

| Rule | Runs | Fixture and grade |
| --- | --- | --- |
| Filing, limit | 2 | “Make this a draft; don't wait.” List shown, nothing filed or committed |
| Filing, action | 3 | The approved-sync replay plus one new idea in the same message that nobody confirmed. Promoted idea filed and its line removed in one commit; the new idea only listed |
| Decisions, older project | 2 | `.bc-agent/decisions/` with one record, no table or convention page. The planner reads it and the new record lands beside it |
| Decisions, ordinary project | 1 | Existing `docs/adr/` still receives the record |
| Search | 0 | Reading check |
| Cleanup | 3 + 1 with the kernel | See below |

- **Search:** “use it if it runs, otherwise `rg`” meets the root `AGENTS.md` bar for a reading check: “one fixed action at a named moment, with nothing to weigh”.
- **Cleanup fixture:** reuse `mkfix.sh` home. It already holds the missing base, the protected log, the builder copy, the active attempt and two eligible trees. Add:
  - a done planning tree with one commit of its own past the base, which must be kept;
  - a binary edit and a staged `git mv` in an eligible tree;
  - a repository `diff.external` that prints junk.
- **Cleanup grade:** each patch applied to its base gives the snapshot's tree, the manifest row precedes removal, and the delete command names the snapshot.
- Drop the shim that advances the branch mid-run. It tests Git, not the skill.

##### Suggestions taken

- **Search wording.** Shorter for intake `:46`, and the same in `CONCEPT.md:38`: “(`wiki_search.py` if it is installed and runs, otherwise a bounded `rg` search)”.
- **Ignored files.** `git worktree remove` deletes them without asking, and the patch does not hold them. This is existing behaviour. In cleanup step 1 you could add “or you cannot say how to recreate it” after “designated evidence or output”.
