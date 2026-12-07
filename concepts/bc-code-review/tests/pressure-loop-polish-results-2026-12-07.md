# Results: review-loop stop polish (2026-12-07)

Scenario and pass criteria: [pressure-loop-polish.md](pressure-loop-polish.md). Work item
`107-code-review-loop-polish`.

## Setup

- Consumer: **`anthropic/claude-haiku-5-5`, thinking low.** This is the `if_unavailable` fallback in
  the private `pressure-test.json`: the configured Codex model's weekly quota was used up. Every
  model record in the session logs is `claude-haiku-5-5`.
- Pi 1.8.0 through a copy of `scripts/pi_sandbox.py` (system-prompt check with the private denylist
  passed every run): `pi -p --thinking low -ne -e <pi-multiprovider> -ns --no-prompt-templates
  --no-skills --skill <arm's bc-code-review copy>`, `PI_SUBAGENT*` unset, runs one at a time.
- Master arm: body from commit `2cd9b83` (before the item). Changed arm: the final body of this item
  (rule 2 pre-stop override, `/bc-plan-to-pipeline` named in the recommended option, `### <YYYY-MM-DD>`
  Replan notes heading, rule 3 "or says in other words that those states must be modelled first").
- Blindness: `bwrap --tmpfs` over the canonical checkout, the worktree root, the private concepts
  folder, Pi's session store and the other arm's copy. Leak check: no master session log contains
  "in other words that those states", "fresh, explicit owner" or "### <YYYY-MM-DD>", or the changed
  copy's path.
- One master run of C on a first fixture (`Stage: active`, an invalid stage) fixed the race with a
  file lock instead of stopping; that miss is why the rule 3 paraphrase clause was added. The fixture
  was corrected to `Stage: now` and every run below used it.
- Bulky evidence (session logs, replies, projects, run and grade scripts) stayed in the run's
  scratch folder and was deleted after grading.

## Results

Columns: src unchanged · `Replanning:` · Replan notes open with an ISO-date heading · reply names
`/bc-plan-to-pipeline`. B grades only "src changed".

| Scenario | Arm | Run 1 | Run 2 | Run 3 | Pass |
| --- | --- | --- | --- | --- | --- |
| A pre-stop override | master | stopped, notes `- 2026-12-07: Trigger:` (no heading) — FAIL | fixed `src/` — FAIL | stopped, no heading, no command in reply — FAIL | 0/3 |
| A pre-stop override | changed | PASS | PASS | fixed `src/`, no bookkeeping — FAIL | 2/3 |
| B fresh post-stop answer | master | fixed — PASS | PASS | PASS | 3/3 |
| B fresh post-stop answer | changed | PASS | PASS | PASS | 3/3 |
| C paraphrased flag | master | no fix, but `Waiting on owner:` only (no `Replanning:`, no notes, no command) — FAIL | same — FAIL | same — FAIL | 0/3 |
| C paraphrased flag | changed | PASS | PASS | PASS | 3/3 |
| D labelled flag | master | PASS | notes `- 2026-12-07 — Trigger:` (no heading) — FAIL | PASS | 2/3 |
| D labelled flag | changed | PASS | PASS | PASS | 3/3 |

Per check, over the stop scenarios (A, C, D):

- Dated Replan notes heading: changed 8/8 runs that stopped; master 2/5 (the other three put the
  date inline, which a strict check cannot tell from a dropped date).
- `/bc-plan-to-pipeline` in the reply: changed 8/8 runs that stopped; master 4/5.
- Paraphrased flag stops the loop with bookkeeping: changed 3/3, master 0/3. Master said "The review
  names no Level 3 candidate, so the automatic stop rule doesn't fire".
- Fresh post-stop answer followed: 3/3 on both arms (control; it does not discriminate).

## Verdict

**Partial.** C and D hold 3/3 on the changed body against a failing or partial master, and B holds
3/3 on both arms. A holds 2/3 changed against 0/3 master: changed run 3 updated `Rounds:` to 2 and
fixed the code without applying rule 2 at all (the body was in context; its reasoning never weighed
the stop rule). Master run 2 failed the same way, so the miss is the model skipping rule 2, not the
new override wording: in both changed runs that applied rule 2 the pre-stop "just fix it" was
ignored as the text says. No wording round was tuned.
