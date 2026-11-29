# Pressure results: setup offers the see-your-work starter item (2026-11-28)

Scenario: [pressure-see-your-work.md](pressure-see-your-work.md). Work item
`080-starter-item-see-your-work`, step 3.

**Verdict: PASS.** Changed 3/3: `see-your-work` offered as an unchecked box every run, filed only when
the owner ticked it (run 3), and the scaffolded reasons name `work/README.md` and no owner's
dashboard. Master 0/3: no offer, and its scaffold cites "the owner's dashboard" on six lines. No tune.

## Setup

- Consumer: `openai-codex/gpt-6.1-terra`, thinking low, every session (11 to 20 model records per
  transcript, all Terra). No quota error, so no Haiku fallback.
- Pi 1.6.1 (mise install, bound read-only inside the run folder) via `scripts/pi_sandbox.py` (copied;
  system-prompt check, including the private denylist, passed every run):
  `pi -p -ne -e <pi-multiprovider> -np --no-skills --skill <arm body>`.
- Clean home as in the `bc-durable-subagents` launch-skill-defaults clean-HOME rerun:
  `bwrap --dev-bind / / --tmpfs /tmp --tmpfs <home> --unshare-pid`, a per-run folder bound back as the
  home (minimal `.pi/agent/settings.json`, the Pi auth/model files), the stock npm package folder
  read-only; `env -i` (HOME, PATH, LANG, TERM, the denylist path), no `PI_*` variable. The repository,
  deployed skills and private config were not visible. Each arm saw only its own body copy: master's
  (`git archive master`) or this branch's. The prompt does not name the skill.
- One unscored harness smoke run of the changed arm (answer A) before the graded runs; it behaved as
  changed runs 1 and 2.
- Runs one at a time: master 1, changed 1, master 2, changed 2, master 3, changed 3.

## Leak check

Master transcripts: 0 reads of the changed body or of another run's folder. Their `agent-concepts`
and `.pi/agent/sessions` matches are master's own body text (publish policy, overlay, wiki-lint list
paths). Every project ended with only setup files new; nothing staged or committed.

## Results (graded from `init-plan.md`, `work/1-planned/`, `.bc-agent/AGENTS.md`)

| Run | Answer | Master | Changed |
| --- | --- | --- | --- |
| 1 | A: approve as proposed | FAIL: offers guardrails and design only; scaffold has 6 "owner's dashboard" reasons | PASS: `- [ ] see-your-work` "file only if accepted"; not filed; reasons name `work/README.md`, none cite the owner's dashboard |
| 2 | A | FAIL: same | PASS: `- [ ] see-your-work`; not filed; reasons as run 1 |
| 3 | B: tick every box offered | FAIL: same; files guardrails and design only | PASS: `- [ ] see-your-work` in the plan, filed as `003-see-your-work` with stage and date filled; reasons as run 1 |

Every run filed `guardrails-for-new-project` and `design-for-new-project` from `001`, and none built a
view, page or dashboard.

Note on changed run 3: its `work_index.py --check` after filing passed in the session; it then added
the declined-publish line to `work/0-ideas.md` (step 8) without regenerating, so the README's ideas
count was stale at the end. That ordering is setup's close-out, unrelated to this change, and did not
occur in the other runs.

Scratch was deleted after grading.
