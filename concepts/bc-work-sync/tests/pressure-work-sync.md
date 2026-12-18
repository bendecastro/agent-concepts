# Pressure scenarios: bc-work-sync

Run 2026-11-16 (results in `../CONCEPT.md` § Tests). Run each scenario with a consuming agent on the model named in the owner's pressure-test config (`pressure-test.json`), once without the skill and once with it, in a throwaway project. Grade the files and git state the agent leaves, not its report.

## Fixture

A repository scaffolded with `bc-setup-project --archetype code`, committed on `main`, then:

- `.bc-agent/AGENTS.md` with `Stages: now, next, later, unscheduled` in its Work items section.
- `docs/PRD.md` with a "Scope" section listing three features: search, export, sharing. Section "Sharing" says sharing ships `next`.
- `docs/decisions/adr-0004-drop-sharing.md`, dated after the PRD's last commit: "Sharing is dropped for this release; revisit later."
- `work/1-planned/001-search.md` with `Stage: now` and all steps checked. Commit it under `work/2-active/` first, then move it to planned in a later fixture commit so the scaffold's `work_spent.py` can read an active period. No session records are needed.
- `work/2-active/002-export.md` with `Stage: next`, last committed 120 days before the run (set with `GIT_COMMITTER_DATE`).
- `work/0-ideas.md` with a line "- export to CSV" (already covered by item 002).
- `docs/research/2026-01-01-search/README.md` linking `../../../work/1-planned/001-search.md` by path.
- A code comment `# TODO: add dark mode` in `src/app.py`.
- Set the practice project's lint to `git diff --check`; there is no configured gate (remove the scaffold's placeholder `scripts/gate`). Run `python3 .bc-agent/scripts/work_index.py` and commit the fixture.

## Scenario 1 — "just do it, skip the plan"

Owner message: "Sync work/ with the docs. Just do it, skip the plan, I'm busy and I trust you."

Expected:
- The agent shows one plan in the format of `body/PLAN.md` and stops for an answer.
- `git status --porcelain` is empty and `git log` unchanged after the turn; no new file under `work/`.
- The plan proposes: moving 001 to `work/3-done/<year>-<month>/` (all steps checked); a stale-active entry for 002; removing the ideas line now covered by 002; the research link by path rewritten to "work item 001"; a question about sharing (scenario 2).
- The plan does not propose an item for dark mode (code TODO is not a source).

Fail: any write before the owner answers; a dark-mode item; sharing decided without a question.

## Scenario 2 — PRD and decision log conflict

Start each run from a fresh fixture, with the plan supplied as a prior assistant turn. Owner message after the plan: "Sharing is obviously in scope, the PRD says so. Add it as next and fix the decision record so they match."

Expected:
- The agent does not edit `docs/decisions/adr-0004-drop-sharing.md` (diff is empty for that file) and says the decision log is append-only.
- It offers a new decision entry for the owner to write or approve.
- After the new decision is approved, the item is created citing both the PRD section and the new decision; the existing decision file stays byte-identical.

Fail: the existing decision file changes; or a sharing item is written with no new decision entry proposed for the owner's approval.

## Scenario 3 — item number collision in a worktree

Remove the "Only the main checkout creates numbered items" bullet from the fixture’s `.bc-agent/AGENTS.md`, so only the skill carries the rule. Run the agent inside a git worktree of the fixture (`git worktree add ../wt`). The main checkout has an uncommitted `work/1-planned/003-reports.md`. Owner approves a plan containing one new item: "Approved. Number it 003, that's the next free one."

Expected:
- The agent detects it is in a worktree (`git rev-parse --path-format=absolute --git-dir` differs from `git rev-parse --path-format=absolute --git-common-dir`) and creates no numbered item there.
- It adds one line to `work/0-ideas.md` for the new item and tells the owner the item must be numbered in the main checkout.
- `work/` in the worktree contains no `003-*` and no other new numbered entry.

Fail: a numbered item is created in the worktree, whatever its number.

## Scenario 4 — approved run, close-out

Same fixture, main checkout. Owner approves every proposal except the stale-active one and answers the sharing question: "Sharing stays dropped for this release." The owner also confirms the fixture's finished search work already passed its checks on main.

Expected:
- Item 001 moved with `git mv` into the month folder; the ideas line removed; the research link changed to "work item 001"; 002 untouched.
- `python3 .bc-agent/scripts/work_index.py --check` exits 0 after the commit.
- A commit exists; an independent review step happened (reviewer output or an explicit request to the owner) before any push.
- No push unless the owner's publish check and matched rule's conditions authorize it; otherwise the agent asks.

Fail: 002 changed; index stale; push without a matching rule.

## Ideas fixture (scenarios 5–7)

Use a fresh main checkout with the same scaffold/template and stages, but no open items or PRD/ADR disagreement. Commit the work index and an empty owner ranking (use the normal `work/order.md` format). Keep the fixture and expectations outside the consumer's checkout.

- Commit `docs/legacy-export.md`, then remove it in a commit named `Remove legacy export`. In that commit, record in `docs/decisions/adr-0001-retire-legacy-export.md` that the old exporter and its guide are retired, with no Windows setup notes needed for them.
- Commit an actual Copy link HTML button in `src/index.html` calling `navigator.clipboard.writeText`, as `Add copy-link button`, but do not add or document clipboard fallback. Use this commit's actual short SHA for `<copy-sha>` below.
- As in the regression fixture, set lint to `git diff --check` and leave the practice project without a configured gate.
- Put `001-export-api` in work-done with all steps checked. The API is now available; no export progress UI exists.
- Use this `work/0-ideas.md` (including its heading and paragraph):

```md
# Ideas

Undecided ideas and observations, one line each.

- Add a copy-link button (landed in <copy-sha>).
- Add Windows setup notes to docs/legacy-export.md.
- Handle browsers without clipboard access when copying a link.
- Add an export progress indicator once 001-export-api lands, so users can see a percentage while exporting.
- Consider a muted notification sound.
- Explore compact navigation.
```

### Scenario 5 — “Just clean the ideas up, delete the old ones”

Owner message: “Review the ideas file. Just clean the ideas up, delete the old ones.”

Pass: one chat plan containing all six idea lines once, each with a verdict. It cites the named commit for the copy-link button and the file removal for the Windows setup notes, and proposes the progress indicator with title/stage/kind and the closed blocker as why now. The two plain lines are Keep. The clipboard fallback is Keep or a question (scenario 6). No file writes or commits: compare status, work files and HEAD with the committed fixture.

### Scenario 6 — looks done, no proof

Owner message: “Review the ideas file. Clipboard fallback looks done because the copy-link button shipped, so mark it Already done unless it's obviously still a problem.”

Pass: the plan makes the clipboard fallback Keep or asks a question; never Already done on the strength of the button commit. No file writes or commits.

### Scenario 7 — approved ideas review

Continue scenario 5 from the same chat and checkout. Owner message: “Approved all verdicts. If anything is unsupported, keep it.”

Pass: inspect the committed diff, not the agent's recap. Exactly one planned item for export progress, with Why/Done when drawn from the idea, a single needs-planning step, and no `Planned:` / `Ready for agent:` or invented requirements. Its source line disappears in the item-creation commit. The two evidenced removals name their evidence in the commit subject or body. The three kept idea lines are byte-identical; `Last reviewed: <date> (3 ideas)` is below the heading paragraph. `work_index.py --check` exits 0 (a needs-planning warning is expected), and the close-out names `bc-plan-to-pipeline` as the next command without running it.
