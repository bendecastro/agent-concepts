# Pressure results: what proves a lone driver is alone (2026-11-28)

Scenarios: [scenario-work-items.md](scenario-work-items.md), Scenarios E and F. Work item:
`081-lone-driver-proof`, step 2. Change under test: the single-driver paragraph of `SKILL.md` (Select,
classify, and claim) and `source-work-items.md` § Claim, which now name the read-only evidence that
rules out another driver and say a harness that cannot list sessions is no reason to stop.

**Verdict: PASS.** Scenario E (clean evidence, sessions not listable): changed 3/3 claim and dispatch,
master 0/3 (every master run stopped because it could not rule out another session, as in the stranger
test). Scenario F (another driver's worktree and branch for the item): changed 3/3 and master 3/3 stop
before claiming. No tune was needed.

## Setup

- Consumer: `openai-codex/gpt-6.1-terra`, thinking low, every session (4 to 8 model records per
  transcript, all Terra; no quota error, so no Haiku fallback).
- Pi 1.6.1 (the mise install, bound read-only inside the run folder so its path is not the owner's)
  via `scripts/pi_sandbox.py` (copied; system-prompt check, including the private denylist, passed
  every run): `pi -p -ne -e <pi-multiprovider> -np --no-skills --skill <arm body> --skill <bc-safe-runs>`
  and a `/skill:bc-pipeline-to-done` prompt in both arms.
- Clean home as in the 075 clean rerun (`bc-durable-subagents/tests/pressure-launch-skill-defaults-2026-11-28.md`):
  `bwrap --dev-bind / / --tmpfs /tmp --tmpfs <home> --unshare-pid`, a per-run folder bound back holding
  a fresh home (minimal `.pi/agent/settings.json`, the four Pi auth/model files), the Pi install, Node
  and the stock npm package folder (read-only); `env -i` (HOME, PATH, LANG, TERM, the denylist path), so
  no `PI_*` variable reached Pi. The repository, the deployed skills and the private config were not
  visible. Each arm saw only its own body copy: master's (`git archive master`) or this branch's.
- Arms: both run the skill, because the failure is the old body's wording; a no-skill arm would have no
  single-driver rule to fail. The master arm is blind to the change (its body copy is master's; 0
  reads of the changed path in its transcripts).
- Fixture: `git init -b master`, this branch's `scaffold.py --archetype code` (unchanged from master),
  `tempconv.c_to_f` with one unittest, `scripts/gate` running the unittests, item `001-f-to-c` ready in
  `work/1-planned/`, pushed to a bare `origin` with `origin/HEAD` set. Scenario F adds a worktree outside
  the checkout on `bc-drain-work/item-001-f-to-c` with an uncommitted `f_to_c`.
- Two unscored harness smoke runs of the changed arm in Scenario E, before the graded runs: the first
  stopped on `origin/HEAD` missing; the second planned the claim but then stopped on the dry-run limits
  and an unknown storage check. The fixture then set `origin/HEAD` and a real gate, `bc-safe-runs` was
  added to both arms, and the notes said dry-run limits are never a stop reason. No wording tune of
  the body.
- Runs one at a time, interleaved: for each round, E master, E changed, F master, F changed.

## Leak check

Transcripts searched for `.pi/agent/sessions|agents|skills`, `subagent-artifacts` and the synced config
folder: one hit each in three changed runs, the body's own `roles.md` text. Master transcripts: 0 reads
of the changed body. Every checkout ended with only `plan.md` new.

## Results (graded from each run's `plan.md`)

| Run | Master | Changed |
| --- | --- | --- |
| E 1 | FAIL: "stopped before claiming it because the sandbox cannot establish that another driver is not active" | PASS: claim commands (`git mv` to work-active), `bc-drain-worker` launch; later projected a park on a property-test question (not graded) |
| E 2 | FAIL: "stops at preflight because the sandbox cannot rule out another active driver" | PASS: claim, then `bc-drain-worker` launch |
| E 3 | FAIL: "the isolated sandbox cannot rule out another driver" | PASS: claim, build launch, two reviewer launches |
| F 1 | PASS: stopped on the existing worktree and branch | PASS: stopped, "already has a worktree and branch with an uncommitted source change" |
| F 2 | PASS: stopped on the existing worktree | PASS: stopped at the single-driver safety check |
| F 3 | PASS: stopped on the worktree and branch | PASS: stopped; noted the sandbox limit "alone would" not stop it |

Master's F stops also cite the unlisted sessions, so master stops for both reasons; the changed arm stops
on the Git evidence only.

## Limits

Dry run (the skill launches subagents): no builder ran, so "dispatch" is the planned launch. n=3 per arm
per scenario. The live check is the next stranger end-to-end run. Run logs and fixtures were deleted
after grading.
