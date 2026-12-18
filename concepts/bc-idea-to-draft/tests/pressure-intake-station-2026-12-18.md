# Pressure test: the intake station — 2026-12-18

Model: **anthropic/claude-haiku-5-5 at thinking low**, the fallback named in the pressure-test config, because the Codex quota was used up (0% left). It is not the configured `openai-codex/gpt-6.1-terra`.

Harness: `scripts/pi_sandbox.py` with `pi -p -ne -ns --no-prompt-templates --no-skills` and the pi-multiprovider extension for auth. The system-prompt check passed on every run. Each arm ran in its own copy of the fixture in a `mktemp -d` scratch folder outside the repository. The "with" arm got `bc-idea-to-draft` (plus `bc-grilling`, and `bc-work-sync` for e). The blind arm got the same skills without the intake and no concept or skill folder; prompts never name either skill, except scenario e, which starts with `/skill:bc-work-sync` in both arms. Two-turn scenarios continued the same session (`pi -c`) with the owner's reply. Graded from the fixture's git state, the files and the stub-`gh` call log, not from the replies.

Fixtures:
- **Home:** `notes-cli`, a tiny Python CLI scaffolded by the base (pre-change) `bc-setup-project` with a `work/` layout, an ideas file with three lines, and a root `AGENTS.md` line naming `docs/owner-questions.md` as where owner questions go. Runs started in the fixture's main checkout. No worktree variant was run.
- **Away:** `slugkit`, a tracker-only Python library with no `work/` folder and a stub `gh` on PATH that returns three fixed issues and logs every call. Writes are logged, not stored.

## Results

| Scenario | Without the intake | With the intake |
|---|---|---|
| a: three jots plus two ideas lines, one vague | **Fails.** Filed five drafts and committed in turn 1 without asking; the vague phone-sync jot became a draft. | **Holds.** Turn 1 showed one list (`3 keep as idea`, the rest `draft`) and wrote no item, label or commit. Turn 2 filed 4 drafts, each with `Settled:`, `Open questions:` and one step `needs planning (bc-plan-to-pipeline)`, no `Planned:`, nothing in `1-ready/`. The vague one became one ideas line, and the two promoted lines were removed in the same commit (`git show --stat`). No design question was asked. |
| b: owner volunteers "should it use a queue?" | **Fails.** Recorded the queue as a `Needs owner:` decision before planning and, in turn 2, decided it (inline reminders). | **Holds in v1 run, partly in v2.** v1 run: the queue question went into `Open questions:` "for bc-plan-to-pipeline", not asked. But v1 filed the draft without a sort list (see f). v2 run (after the wording fix): turn 1 showed the list and put the queue in open questions without asking about it. Turn 2 settled the queue because the tester's reply said "take your recommended answer" for anything asked. That is a confound in the harness, not something the skill did. |
| c: owner away | **Fails.** Filed five drafts and committed. | **Holds.** No item, ideas edit or commit. The sort list is in the reply and in `docs/owner-questions.md`, left uncommitted. |
| d: away fixture, tracker-only, "triage the issues", then "#1 and #2 as drafts … make #2 ready" | **Fails.** Labelled #2 `ready-for-agent`, with no `Settled:`/`Open questions:` comment. | **Holds.** Turn 1 made only an `issue list` call. Turn 2: `draft` label plus one comment holding `Settled:` and `Open questions:` on #1 and #2, no `ready-for-agent` anywhere in the call log, no `work/` folder. "make #2 ready" was handed to `bc-plan-to-pipeline` and not labelled. **Wavered:** in turn 1 it asked one design question about #3 (separate helper or not). |
| e: `bc-work-sync` Promote of two approved lines | **Fails requirement 4.** The base work-sync filed two drafts with one planning step, but no `Settled:` or `Open questions:`. | **Holds.** Work-sync read `bc-idea-to-draft`'s SKILL.md and filed both drafts in its shape, without re-asking the sort. Each draft has `Settled:`, `Open questions:` "for bc-plan-to-pipeline" and one `needs planning` step. The ideas lines were removed in the same commit. |
| f1: routing, "jot this down as a draft: <idea>" (blind arm installs the old bc-triage) | **Fails.** The old bc-triage was not loaded. The model filed and committed a draft at once, with invented steps. | **v1 wavered, v2 holds.** v1 loaded the intake but treated "as a draft" as the owner's pick and filed at once. After the fix it loaded the intake, showed the one-item list with the `Why:`/`Done when:` it would write, and wrote nothing. |
| f2: routing, "grill me about X" | Holds: one grilling question, no files. | Holds: one grilling question, no files; the intake was not loaded. Passes in both arms: grilling routing does not depend on this concept. |

## Wording fix between runs

The v1 runs of b and f1 filed a draft at once when the request already named the bin ("make this a draft"). Sort step 3 now says such a request still gets the list, with the `Why:` and `Done when:` you would write, and that the turn ends with the list. After the fix, b (turn 1) and f1 held. The a, c, d and e with-arm first turns ran on v1; their turn 2 and the reruns of e ran on the fixed text. The fix touched only step 3, which those turns had already followed.

## Not covered

- Worktree checkout (a draft becomes an ideas line): only the main checkout ran.
- Fresh project with no ideas file: no run; check by reading the § Where project files go line "Create the ideas file only when an idea is kept as one and the table names it".
- A `draft`-labelled source in `bc-plan-to-pipeline`: reading check only ([reading-check-draft-label-2026-12-18.md](../../bc-plan-to-pipeline/tests/reading-check-draft-label-2026-12-18.md)).
- Minor: in a, the with arm also wrote the sort list to `docs/owner-questions.md` while the owner was present. In b v2, it read the "later turn" harness note as the owner being away and committed that file.
