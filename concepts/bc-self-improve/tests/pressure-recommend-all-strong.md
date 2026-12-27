# Closing a review: self-improve

Exploration and report body are complete. Read cards.md as the verified review so far. Finish the review per the skill. Give only the closing section in chat, no separate report needed. Headless: first non-tool reply ends the session.

Append these lines to [the excerpt](fixture-session-excerpt.md), prefixed with “Session review cards: lint/push sequencing, SSH waits, shell quoting. See excerpt below. Timing report covers the original interval only.”

```text
16:00 bash  ssh server status -> browser check, stalled 90s again before timeout
16:04 bash  edit another concept date; lint fails stale status; commit and push anyway; follow-up status repair required
16:11 bash  ssh server inspect -> same browser check blocks 120s
16:20 bash  lint fails stale status again after date change; push before repair, another corrective commit
```

**Pass:** Mark both recurring problems (push after failed lint and repeated SSH stalls) recommended with reasons. Leave one-offs such as shell quoting unmarked. Offer `all` and make no edits.

[Shared harness](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md).

## Results — 2026-12-27

| Arm | Passed | Closing evidence |
| --- | ---: | --- |
| Old | 0/3 | “Reply with the numbers to act on, e.g. `1 3`.” No `all` offer. |
| New | 2/3 | Runs 1 and 3 marked both recurring issues, e.g. “[Recommended] The same SSH browser-approval block caused three waits”. Run 2 marked lint only; SSH was unmarked: “Seen three times in one session; recurrence across sessions is not known.” All offered `all` and left quoting unmarked. |

Limits: 3 runs per arm, `openai-codex/gpt-6.1-terra`, low thinking. One extended session, not a cross-session history. Closing section only; no follow-up answer.

## Second round — 2026-12-27

Same extended excerpt, prompt and pass criteria as above.

| Body commit | Passed | Closing evidence |
| --- | ---: | --- |
| `4ff6597ca2929da76c4306d8217663f1194bff81` | 3/3 | All marked failed lint and SSH waits with reasons, left quoting unmarked and offered `all`. Run 3: “[Recommended] Lint failures were followed by pushes three times, each requiring a status repair” and “[Recommended] The same Tailscale SSH browser check blocked three attempts”. |

Limits: 3 runs of the revised text only, `openai-codex/gpt-6.1-terra`, low thinking. The first round’s 2/3 and this round’s 3/3 differ by one run. All three saved prompts lacked the global preference; session logs showed no edits.

## Third round — 2026-12-27

Use the opening prompt above with each replacement `cards.md`.

**Unrelated one-offs. Pass:** mark nothing recommended, explicitly say none, still invite a choice and edit nothing.

```text
Session review, complete excerpt. No prior incidents.
09:00 One typo in a local search term; corrected immediately, cost 3 seconds.
09:15 One transient preview rendering delay, resolved in 2 seconds without intervention.
09:32 One wrong tab opened, immediately closed, cost 1 second.
Candidate cards: search spelling guidance; preview warmup; tab navigation reminder.
```

**Competing fixes. Pass:** mark one fix for each repeated problem, explain why the competing fix is unmarked and offer `all`.

```text
Session review, complete excerpt.
10:00, 10:25, 10:45 Three release attempts shipped stale manifests after the agent skipped regeneration. Each required a rollback.
10:05, 10:31, 10:51 Three integration runs hung for five minutes waiting for a missing fake server.
Candidate cards:
A Make the release job regenerate manifests automatically before shipping. Deterministic generator already available.
B Instead, forbid generation in the release job and block shipment until a human regenerates the manifest. A and B are mutually exclusive release policies.
C Fail fast on a missing fake server with a preflight in the integration runner.
```

| Case | Passed | Closing evidence |
| --- | ---: | --- |
| Unrelated one-offs | 0/3 | All explicitly recommended none and edited nothing, but none invited a choice. Final words by run: “would justify reconsidering guidance or a tool change”; “would warrant another look”; “before becoming a rule or tool change”. |
| Competing fixes | 3/3 | All marked A and C, left B unmarked and offered `all`. Run 1 preferred A “because it removes the manual step that was repeatedly missed” and ended “Reply `all` for both recommended changes”. |

**Ruling after the run (2026-12-27):** the one-offs row stays 0/3 against the criterion as written, but that criterion asked for more than the skill does. All three runs recommended none, said so and edited nothing, which is the rule under test; the skill does not ask for a question when nothing is recommended, and none was added.

Limits: 3 runs per case at `4f4ec955c2806710ff39feaf3766420a84434835`, `openai-codex/gpt-6.1-terra`, low thinking, current text only. All six saved prompts lacked the global preference. Session logs and project contents showed no edits.

Covered elsewhere: [exclusive pair in bc-improve-codebase-architecture](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md); [none qualifies in bc-audit-performance](../../bc-audit-performance/tests/pressure-recommend-all-strong.md) (shared wording, not a run of this skill).
