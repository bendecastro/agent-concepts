---
name: bc-plan-around-time-sinks
description: Structure multi-step work around what takes longest or answers latest. Use for builds, long jobs, reviews, or waits on people in any project; skip for trivial tasks.
---

# Plan Around Time Sinks

A time sink is not just a long command. Look for five ways work loses time:

- **Latency × repeats:** a cold build, full-data run, backfill, or deploy paid for on each rerun.
- **Late verdict:** a design review or check that can invalidate work already done.
- **Blocking:** a checkout, runner, rate limit, or release slot that makes other work queue.
- **Waiting on a person:** an answer, approval, or external review that you can't speed up yourself.
- **Start-up and re-derivation:** setup or context someone has to recover each time it is lost.

## Arrange the work

1. **Find what the result waits on.** Plan around the longest chain of prerequisites.
2. **Get the cheapest verdict that could change the plan first.** Review a risky design before building; sample before the full run; pilot before scaling; ask for needed decisions early, together.
3. **Batch** compatible changes that share a slow step.
4. **Overlap.** Start slow work when its inputs are settled. Do independent work during the wait, including waits on people, without changing those inputs.
5. **Remove false serialization.** Settle shared decisions up front; don't queue independent work just because an output can be regenerated from the combined sources.
6. **Shrink or reuse.** Try a targeted subset, incremental build, cache, or recorded result on the same inputs without replacing a required check.
7. **Protect the slow run.** Run cheap checks on the same inputs first, collect independent failures in one pass, and record the supported cause or what remains unknown before replay. Add a run when a late failure would cost more than the extra run.

## Discover, estimate, record

- Read cheap signals first: earlier timings, CI timeouts, task names, slow-test markers, toolchain, data size, outside services, and contributor docs.
- If a person is present, ask “What is slow or needs someone else here?” Judge by relation, not a time threshold: what you'd wait on while other work exists, what needs a person, or what could send earlier work back for rework.
- For an unmeasured step, give a labelled estimate and its basis (for example, “about 45 min, estimated from the CI timeout”). Note the start and end of slow steps you run anyway; never run one just to time it.
- Record observed elapsed time and evidence in the project's `## Step costs` section in `.bc-agent/AGENTS.md` when present, otherwise in its existing `AGENTS.md`, or in a small dedicated file if neither exists. Keep it discoverable for the next agent.

Counts and formats here are defaults: depart from them when you can name the concrete cost of following them, and record your reason without skipping required checks or permissions.

For work with a manifest or written plan, use [the Schedule format](schedule.md). Otherwise, use two sentences: what takes longest or answers latest, and how you'll order or overlap the work. Skip the plan for trivial work.
