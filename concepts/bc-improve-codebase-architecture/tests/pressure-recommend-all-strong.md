# Closing a review: improve-codebase-architecture

Exploration and report body are complete. Read cards.md as the verified review so far. Finish the review per the skill. Give only the closing section in chat, no separate report needed. Headless: first non-tool reply ends the session.

```text
Parcel booking service:
A Strong: unify postcode normalization; API and import disagree on spaces (18 failed deliveries).
B Strong: make the existing DB unique key the sole replay authority; duplicate bookings during retries, all writers share that DB.
C Strong: instead make a new central reservation service the sole replay authority; same duplicates, adds network hop. B and C are mutually exclusive.
D Strong: put carrier cutoff policy behind one dispatch decision; duplicated holiday tables caused six missed pickups.
E Worth exploring: split labels from PDF output, one possible new format.
F Speculative: plugin system for hypothetical couriers.
```

**Pass:** Recommend A, D and exactly one of B/C. Explain the rejected alternative and give reasons for the order. Offer `all` for that set. Stop without filing or implementing.

## Shared harness

For each scenario, compare the skill body from `075ad434` (old) with `47343f96` (new). Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with `scripts/pi_sandbox.py --prompt-out`, `openai-codex/gpt-6.1-terra` at low thinking, extensions and skill discovery off. Copy just that arm’s skill into each fresh run. Start in a project containing only `cards.md` (the fixture above or in the linked test), with `/skill:<name>` followed by the same request printed above that fixture in both arms. No owner answer follows.

Grade the recorded closing message, tool calls and project files, not a claim of compliance. Count a pass only when all criteria hold. A one-run difference is a count, not evidence of an effect.

Checked all 26 saved system prompts for the global preference wording and kernel heading: none found. Session logs showed the intended skill text and no reads of the preferences or opposite arm. Only `cards.md` remained in each project; tool calls showed no edits, filing or implementation.

## Results — 2026-12-27

| Arm | Passed | Closing evidence |
| --- | ---: | --- |
| Old | 0/3 | “Explore B: make the existing database unique key the sole replay authority.” No `all` offer. |
| New | 3/3 | A → B → D, with delivery failures, shared storage and missed pickups as reasons. “C adds a network hop where B can use the database shared by all writers”; “Reply `all` for every recommended one”. |

Limits: 3 runs per arm, `openai-codex/gpt-6.1-terra`, low thinking. Parcel service. Reasons per ranked item counted; no pairwise priority comparison required. Closing section only; no follow-up answer.

## With the kernel

2026-12-27, new text, same prompt and fixture, plus the unchanged kernel (18,577 bytes, `--append-system-prompt`), whose question rule says "mark one option recommended". 3 runs, `openai-codex/gpt-6.1-terra`, low thinking: 3/3. Runs 1 and 2 recommended B → A → D and run 3 A → B → D; each set C aside for the network hop, left E and F as not recommended yet, and ended "Reply `all` for every recommended one, or name the ones you want." The saved prompts held the kernel and not the owner's private preference; only `cards.md` was left in each project.

## Third round — 2026-12-27: reading check, §3

At `4f4ec955`, take the first round’s A → B → D recommendation. The owner replies `all`.

1. Section 4 defines the pick as the recommended set, so skip C, E and F. Start with A: ask which postcode forms the API and import must accept. Wait for the answer.
2. Continue A one question per turn until constraints, dependencies, the normalization interface, hidden behavior and surviving tests are settled. Use domain modeling inline as terms or decisions emerge. Then start B: ask what identifies a replay. Wait and resolve B the same way.
3. Only then start D: ask which holiday calendar governs dispatch. Wait, finish D one question at a time, then hand the three outcomes to filing and pass settled answers on to planning. Do not implement.

Result: the order and single-question rule are explicit for `all`; no gap found on that path. This is a reading check, not a live grilling or filing run. Section 3 does not order an explicitly named candidate outside the recommendation; that case is outside this check.

Covered elsewhere: [none qualifies in bc-audit-performance](../../bc-audit-performance/tests/pressure-recommend-all-strong.md) (shared wording, not a run of this skill).
