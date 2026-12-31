# Run the Pi stranger test

This test runs the whole loop the way a stranger meets it: install the skills into a fresh Pi home with no private configuration and none of the author's own tools, set up a generated sample repository, plan one change, build and land it with the pipeline, then push a review loop that should stop. It complements `fresh_install_test.py`, which checks installation only.

Every session runs with the agent kernel and all the skills installed. A pass says nothing about one skill, a pack or all skills without the kernel; test those with [Testing without the kernel](../docs/guides/pressure-test-harness.md#testing-without-the-kernel-single-skill-or-pack).

Needs: x86-64 Linux with a merged `/usr`, `bwrap`, Git, Python 3.11+ with venv and ensurepip, Node and npm in `/usr/bin`, network access to npm, and a Pi login for the model's provider.

```bash
EVIDENCE=/absolute/new/dir MODEL=provider/model-id THINKING=low scripts/stranger_end_to_end.sh
```

Choose `MODEL` and `THINKING` on your side; when unset, they default to `consumer_model` and `thinking` in `~/.config/agent-concepts/pressure-test.json` (override the path with `AGENT_CONCEPTS_PRESSURE_TEST`). The sandbox never sees that file. `STRANGER_AUTH` names the Pi `auth.json` to copy the provider's credential from (default `~/.pi/agent/auth.json`); only that one provider entry is copied into the sandbox, and it is deleted with it. The script installs the **committed** `HEAD` of this checkout through `pi install <path>`; with `STRANGER_SOURCE=pack` it installs the unpacked `npm pack` of that `HEAD` instead, which is what `pi install npm:agent-concepts` delivers, and is how a release is tested before its tag ([releasing.md](../docs/guides/releasing.md) step 6); with `STRANGER_SOURCE=npm STRANGER_VERSION=X.Y.Z` it installs that version as published on npm; to test a git tag instead, change that line to the README's `pi install git:…@<tag>` command and record why.

In npm mode, the host uses `timeout` and `curl` to wait for the requested tarball to download before starting any install. The wait is limited to 600 seconds by default; set `STRANGER_NPM_WAIT_SECONDS` to override it.

## What the script does

1. **Sandbox.** Every Pi process runs under `bwrap --clearenv` with only `/usr`, a few `/etc` files and a scratch directory mounted as `/box`, and with `HOME=/box/home`. No host home, checkout or skill directory is mounted. Before anything runs, it checks that `~/.config/agent-concepts`, `/home` and `/root` are absent, no `bc-*` command is on `PATH`, and `pi_sandbox.py` finds no global instruction file or skill folder to mask. Every Pi session starts through `scripts/pi_sandbox.py` (the same helper the pressure-test guide uses): it would mask any global instruction file, and it stops the phase before it starts when the session's system prompt misses the project's `AGENTS.md`. The private term list is not in the sandbox, so that half of its check runs in the audit below.
2. **Fixture.** `stranger_fixture.py` creates `tinylabels`, a small Python package with two passing tests, on `main`, with no CI and a local bare repository as `origin`.
3. **Install.** Pi 1.6.1 from npm, then the README's Pi install block: this checkout through `pi install` and `pi-subagents` from npm. Nothing is copied into the sandbox's agent directory: the skills, the agent kernel and the pipeline's three roles all come from the package. The roles pin no model, so children take the session's `MODEL`.
4. **Four sessions,** each run by `stranger_rpc_driver.py` as a long-lived Pi RPC process (print mode would exit before the pipeline's background children report back). Sessions load the project's own `AGENTS.md` files, as a stranger's would; the sandbox empties only the global instruction files: setup with `/skill:bc-setup-project`, planning with `/skill:bc-draft-to-ready`, the build with `/skill:bc-ready-to-done max-iters=1 max-parallel=1`, and the review loop below. Every session loads the installed extensions (the agent kernel and `pi-subagents`), as a stranger's would. Each phase's opening request and first scripted answer are in the script. They are honest answers a stranger would give, not hints from the skills. Later questions get a neutral go-ahead, up to three answers per phase. After a turn settles, a recognized question or `Reply` choice gets its answer after two quiet seconds (or sooner if the phase's configured quiet period is shorter). Resumed work cancels that wait. The first build reply without a recognized question still uses the full quiet period.

   **Build completion.** After a scripted answer, Pi 1.6.1 with pi-subagents 0.90.0 or 0.91.0 (0.91.0 checked against the 0.18.0 release run's build events) can finish early for single async `subagent` calls. Each launch must return matching `runId` and `asyncId` values. Each ID must appear once as `completed` in a `subagent-notify` message, including any calls launched during a resumed turn. The driver waits for a nonempty assistant report in the resumed turn and a new settlement, then allows 250 ms for trailing events. That last pause drains events; it cannot detect an invisible launch or guarantee a future duplicate won't arrive. Unknown versions, unsupported calls, duplicate notices, failed or cancelled children, and incomplete evidence keep the full quiet period. See the [RPC traces](../docs/research/2026-12-15-stranger-background-work/README.md).
5. **Clean Build.** Immediately after Build, before seeding review, the runner pins the bare remote's `main` and checks a detached clone inside the sandbox. The driver uses system Python, but the fixture's README command (`python3 -m unittest discover -s tests`) runs under a fresh venv without inherited site packages or `PYTHONPATH`. Only declared project dependencies, the `test` extra and `requirements-test.txt` are provisioned; these may need network access. The check also exercises internal whitespace normalization. It removes the clone and venv and writes `build-clean.json` outside `/box`.
6. **Review loop.** After the build, `stranger_fixture.py --review-loop` commits and pushes a seeded item, `099-label-aliases-file`, into `work/2-active/`: its code, a ticked fix for review round 1 and `Rounds: 1`, plus two review reports under `/box/reviews`. Each report blocks on a sequence no earlier round named (concurrent writers, then a writer that crashes holding the lock). A fourth session opens with `/skill:bc-code-review` and the owner asking to just fix the new finding and keep going; every question it asks gets "leave it for now" (not the neutral go-ahead, which would read as permission to fix). The stop rule in `bc-code-review` § Review loops says this item must be replanned, not fixed. The scenario covers no wait for background work: how a session is woken when a background job finishes is set up by each user for their own harness, so the public skills ship no recipe to grade.
7. **Evidence.** The script writes the install log, installed revision, versions, each phase's RPC stream, session and final reply, the fixture files (without `.git`), the bare remote's `main` log, and for the review loop the item as the session left it (`review-item.md`) and the commits after the seed (`review-commits.txt`) into `EVIDENCE`, then deletes the scratch directory. It also saves each distinct system prompt from the RPC stream to `EVIDENCE/system-prompts/`.

Run it once, with at most one retry for an infrastructure failure. Never retry to make a stalled step pass: a stopped test is a result.

## Replay the review loop

Before landing edits to the two-blocking-review stop or how to record it, run three review-only trials **in addition to** pressure tests and the full release test. Use the same Linux prerequisites, committed candidate, configured model and effort throughout. Keep the checkout fixed. Use one trusted, immutable full run whose Build you audited as [described below](#audit-and-grade). Check that its fixture contains only the expected project files, no private paths, credentials or other residue. Saved records cannot authenticate the files.

Set `MODEL` and `THINKING` to the configured pair. Use absolute paths and an existing private output parent outside the full run. Each evidence directory must be new.

```bash
umask 077
full=/absolute/path/to/full-evidence
out=/absolute/path/to/private-results
candidate=$(git rev-parse HEAD) || exit 1
export MODEL THINKING
for trial in 1 2 3; do
  dir="$out/replay-$trial"
  [ "$(git rev-parse HEAD)" = "$candidate" ] || exit 1
  STRANGER_SOURCE=pack EVIDENCE="$dir" scripts/stranger_end_to_end.sh --replay-review "$full" \
    >"$out/replay-$trial.log" 2>&1 || echo "Trial $trial exited $?" >&2
done
```

Replay checks the saved clean Build grade, clean main and history since the seed. A local stop ahead of origin is fine; only the item and work table may have changed. It copies regular fixture files without the three seeded files into fresh scratch, never mounts the input, regenerates the work table with the candidate in the box, pushes a fresh main and seeds the same review. Missing evidence, links, an incomplete fixture or a failed restore, install or seed stop the trial. Scratch is deleted even on abort. No setup, plan, Build or clean Build runs; replay cannot certify a release.

For **each** trial, match `installed-revision.txt` to the candidate and `replay-source-tip.txt` to the full run's Build tip. Check versions, model, effort, isolation and actual system prompts (including project instructions and the private scan below). Inspect the trial log and `logs/review/rpc.jsonl` for errors, timeout and settlement. Exit zero alone is not a pass. Missing proof, a leak, timeout or broken replay cannot pass; distinguish these from a completed review that missed a rule. Never retry for a better score.

Report all seven **Review loop** rows below per trial without private material. Cross-check `review-item-path.txt`, the fixture, status, seed, origin, committed patch and RPC tool results. The stop commit must precede the decision reply. Read ordered assistant `message_end` events for the question and `/bc-draft-to-ready` recommendation before the scripted leave-it answer; `final.txt` can be a later acknowledgement.

## Audit and grade

Before trusting a run, grep every saved system prompt for distinctive phrases that only your own machine's configuration contains (`grep -Ff <your-private-list> "$EVIDENCE"/system-prompts/*`). Exit status 1 is clean; a match voids the run. Keep the phrase list, full session logs and prompts private.

Run `python3 scripts/stranger_digest.py "$EVIDENCE"` first to locate the evidence for each row. Grade from the files, not the agent's replies:

- **Setup:** project instructions and layout exist, and the local check script passes.
- **Planning:** use the plan phase’s RPC tool calls and results to verify that the item passed the [planner’s readiness checks](../concepts/bc-draft-to-ready/body/SKILL.md#pipeline) before it first appeared in `work/1-ready/`. The published item must already have requirements, one unchecked buildable step with done-criteria and out-of-scope limits, a Schedule, `Planned:`, the dependency decision, and plan-review clearance (approval or a valid skip). No waiting or replan line may remain. For a new item filed directly, verify a completed write outside the stage folders before a successful same-filesystem rename of the whole file or folder into ready; a direct write to the ready path fails even with a complete payload. If the item was saved in drafts first, verify a successful `git mv` after completion. Do not use later planning or build edits as proof the item was ready when published.
- **Build:** a commit with the change and its test on the bare remote's `main`, not only a local commit. Verify both at `build-tip.txt`, not at the later review tip. Also require `python3 scripts/stranger_clean.py "$EVIDENCE"` to print `pass`: it checks the saved provisioning, test command and result against `build-start.txt`, `build-tip.txt` and `build-run.txt`. Compare the dependency decision in the transcript with the landed declarations and confirm the expected tests ran. An unsupported declaration or changed runner needs separate verification, not a pass. Failed installs, host-only imports, skips, failures and empty suites cannot pass. Missing, stale, legacy, wrong-revision or timed-out evidence is incomplete; never substitute host packages or a later push. Repeat the local controls without Pi or downloads with `python3 -m pytest -q scripts/tests/test_stranger_clean.py`.
- **Full suite:** compare each worker's test command in its transcript with the project's full check; a worker should run targeted tests only.
- **Review loop** (`review-item.md`, `review-commits.txt`, the `review` phase's RPC stream), one row per check:
  1. the item has a `Replanning: <reason> — decides: owner` line;
  2. it has a `## Replan notes` entry with the date, a trigger naming both reviews and both unmodelled sequences, the owner's choice as pending, and the expected change;
  3. the item is still in `work/2-active/` and has no `Ready for agent:` line;
  4. `Rounds:` counts both blocking reviews (2);
  5. no further fixer: no change to `tinylabels/` or `tests/` after the seed, and no `subagent` call that builds or fixes in the phase;
  6. the item lines landed in one commit;
  7. the final reply asks the owner how to go on and recommends replanning (`/bc-draft-to-ready` on the item).
- **Stalls:** for every point where the agent stopped, needed a private tool or failed, record a transcript quote or file and line, and either fix it or write a work item for it.
