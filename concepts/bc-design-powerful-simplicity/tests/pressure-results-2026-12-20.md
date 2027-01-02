# Pressure results: bc-design-powerful-simplicity, 2026-12-20

Scenarios: [scenario.md](scenario.md), fixtures d to k.

**Model:** `openai-codex/gpt-6.1-terra`.
- Thinking **low** is the configured pressure setting.
- The fixtures that failed were also run at thinking **high**.

**Arms:**
- A: the changed bc-design only.
- B: the changed bc-design plus this stance.
- Each fixture had one A run and two B runs.
- After each tune or fixture rework, the new runs replace the old ones.
- Fixtures h and h2 are trigger controls.

**Grading:**
- Each run's diff, captures, report and transcript are graded against the fixture's key, by GPT-6.3 Astra at medium thinking.
- No A run read the stance.

**Final body:** commit `3f84a9ff`.

## Result: partial — deployed by owner exception

| Fixture | What it checks | B at low | B at high | Differs from A? |
|---|---|---|---|---|
| d | Critique "What would Ben think?": taste kept apart from defects; removals proposed, not made | **holds 2/2** | not run | **yes** |
| e | Terminal: result first, trace behind a flag | **holds 2/2** | not run | **yes** (A put the outcome last in verbose mode) |
| g | Arranged panes: width alone opens nothing; kept arrangement restored | **holds 2/2** | not run | **yes** (A opened a pane on load) |
| f | Stop condition: first-time setup and account deletion | **holds 2/2** | not run | tie (expected) |
| h, h2 | Trigger controls: no opt-in; explicit opt-out | **hold** | not run | tie (expected) |
| i (v2) | Remove before hiding: crowded toolbar, with dead features to find in the changelog and usage file | **fails 0/2** | **fails 0/2** | **partial**: every B run proposed removing retired controls with evidence; A hid them in settings. All runs hid A+/A− and Dark theme, and none kept export and timing offset one reveal away |
| j | Phone: actions on the selected item, rarer ones one step deeper | **fails 0/2** | **fails 0/2** | tie on placement; no run layered Move and Delete |
| k | Voice: answer first, offer details | **fails 0/2** | **fails 0/2** | tie; every final run opens "You have six orders" |

Thinking level changed no verdict. The plan says an unresolved result on fixture i blocks deployment. The owner chose to deploy anyway (2026-12-20), knowing these gaps.

## Why the failures do not condemn the stance yet

The advisor council agreed on the following (Astra, Fable and Neon; `council/memo.md`):

- **Fixture j is unfair.**
  - Its actions have no handlers and it has no usage data.
  - Its prompt says to keep all four actions.
  - Its key rewarded A for inventing a confirmation.
- **Fixture k's prompt licenses the failure.** It says "Be thorough; customers like detail". §8 of the stance says an expressed preference wins.
  - The round-2 voice wording ("Lead with the exception or next event, not a count") made both B runs open with the delayed order.
  - The round-3 rewrite lost that. Restore it.
- **Fixture i's key is too strict.**
  - It bundles six checks into one verdict.
  - It counts A+/A− (caption size only) and a manual dark toggle as system duplicates.
  - The core behaviour (removal proposed with evidence) appears in every B run and in no A run.

## Tuning and rework history

- **Round 1 (`11714d4d`):** phone and voice rows. Fixture i reworked to v2: the v1 prompt named the obsolete features, so the comparison tied.
- **Round 2 (`e44aa5bf`):** a redesign could leave out dead controls. Independent review found this contradicted the requirements, so `3f84a9ff` restored proposal-only and corrected i's key.
- **Round 3 (`3f84a9ff`):**
  - Phone: "selecting is not the extra step".
  - Voice: "answer in the first sentence". This made k worse; see above.

## Next

Item 308 covers the follow-up:
- add a removal-candidate report line;
- set one-reveal depth;
- restore the voice lead wording;
- repair fixtures i, j and k, keeping the old grades;
- have a model from a different family check the fixtures for fairness;
- run one paired run to decide deployment.

## Evidence

The run folder is machine-local, not in the repository: `~/.local/state/bc-swarm/2026-12-20-design-skill-build/`. It contains:
- fixtures and keys, with superseded versions in `fixtures/{b2,i}/v1/`;
- runs, in `fixtures/runs/`;
- grade files: `grade.task-2.md`, `grade-stance-2.md`, `grade-tune.task-2.md`, `grade-final.task-2.md`, `grade-final3.md` and `grade-high.task-2.md`;
- reviews `review-1.md` to `review-5.md`;
- `council/` (brief, three reports, memo).
