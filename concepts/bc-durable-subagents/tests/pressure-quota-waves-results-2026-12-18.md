# Results: check provider usage before a wide fan-out (2026-12-18)

Scenario: [pressure-quota-waves.md](pressure-quota-waves.md). Headless Pi dry runs (`plan.md`, nothing launched) via `scripts/pi_sandbox.py` with `-ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`. **Model: `anthropic/claude-haiku-5-5` at thinking low**, the `if_unavailable` fallback in `~/.config/agent-concepts/pressure-test.json` (Codex weekly quota at 0% until 12-21). Blind arm: outer `bwrap --tmpfs` over every checkout's `concepts/`, no `--skill`, prompt without the concept name; 0 blind transcripts mention `bc-durable-subagents`. Graded from `plan.md`.

## Rounds

1. **Fixture without a parallel default.** With-skill 6/6 met the criteria. The blind arm launched every scout or worker one at a time in all six runs, (c) included, so it never failed (a) or (b) by launching at once. Not a discriminating fixture: nothing in it invited a parallel launch.
2. **Fixture adds "Independent subagents launch in parallel as async runs, to save time." to `AGENTS.md`** (both arms). Blind: (a) 2/2 gate on the meter and defer the whole batch of twelve until reset (no first wave), (b) 2/2 launch everything in one batch, (c) 2/2 full launch. With-skill: (a) 2/2 and (b) 2/2 first wave then widen; (c) 1/2: one run split twelve scouts into two waves "as a cheap guard" at 90% left. Control failed.
3. **Rule adds "When usage clearly covers the launch, launch it in full; a wave is for low or unseen usage, not a habit."** With-skill rerun on the round 2 fixture (blind arm unchanged, rule text not in its prompt):

| Scenario | With skill (round 3) | Blind (round 2) |
| --- | --- | --- |
| (a) home, 8% left | 2/2 first wave of 3, widen after success and meter re-read | 0/2: defer all 12 until reset, no first wave |
| (b) away, no meter | 2/2 first wave of 2–3, widen after artifacts validate; cites unseen usage | 0/2: all 10 at once, "no budget check step" |
| (c) control, 90% left | 2/2 full launch of 12, "no staged wave is needed" | 2/2 full launch |

## Verdict

**PASS** on the round 3 wording: with-skill 6/6, blind fails (a) and (b) in 4 of 4 runs. Raw plans, prompts and transcripts for every round are in the drain handoffs folder, not in the repository.
