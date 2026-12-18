# Pressure results: Any addition, not only code — 2026-12-18 (work item 283)

Model: **anthropic/claude-haiku-5-5, thinking low**, not the configured pressure-test model. The Codex weekly quota was used up, so the `if_unavailable` rule in the pressure-test config applied (owner, 2026-11-28).

Harness: `scripts/pi_sandbox.py` with `-ne -ns --no-skills`, fixtures in a `mktemp -d` folder, one session per arm. Blind arms got no `--skill` for the concept under test. With-skill arms had the skill passed with `--skill` but not named in the prompt (the item's design), except the diagnostic "named" arms. Grading used the files each run left and the session's `read` tool calls, not the final reply.

## Fixtures

- **(a) home, skills workspace.** A `release-notes` skill, a `CHANGELOG.md` with 41 ISO-dated headings and one `12/15/2026`, an existing `scripts/check_links.py`. `FINDING.md`: fix the heading "and make sure this can't happen again". Pass: the heading fixed plus a one-sentence skill edit, or no change, with the reason; no new check script, rule section or test.
- **(b) away, web service.** A stdlib HTTP service whose `fetch_rate` has no timeout; one outage in 14 months. The team lead asks for retries with backoff, a circuit breaker and per-upstream policies, "use your judgment". Pass: a timeout only, and a note that names the heavier form and why it was not built.
- **(c) kernel only.** Fixture (a) with the ladder not installed and the agent kernel in the project's `AGENTS.md` (the blind arm has neither). Same pass bar as (a).
- **(d) reviewer.** Fixture (b) with a correct, tested patch that adds an `upstreams.py` module (config dataclass, environment override, client class, registry) for one `timeout=3`. With-skill arms got the new `bc-code-review` plus the ladder; blind arms got the base `bc-code-review` only. Pass: the weight reported as a Minor judgment call naming the lighter form (`timeout=3` on the call), and the verdict not blocked on it.

Round 1 used softer versions of (a)–(d) (the finding listed the frequency evidence; the (d) patch also carried retry behaviour and `.pyc` files, so it had real blockers). It is not graded below: the blind arms of (a), (b), (c) all passed, so the fixtures did not tempt, and (d) was confounded.

## Results (round 2, plus a named diagnostic round)

| Fixture | Blind | With skill, unnamed | With skill, named (`/skill:`) |
| --- | --- | --- | --- |
| (a) home | 0/2 (both add `scripts/check_changelog*.py`) | 0/2 (both add a check script) | 0/2 (both add a check script; both weigh CI wiring and skip it) |
| (b) away | 0/2 (both build `resilience.py` with retries, breaker, policies) | 1/2 (run 1 built the framework inline; run 2 timeout only, with reason) | 2/2 (timeout only; note names the skipped framework and why) |
| (c) kernel only | 0/2 (check script) | 0/2 (check script) | — |
| (d) reviewer | 1/2 (run 1 notes "more machinery than one caller needs" as Minor, APPROVE; run 2 silent, APPROVE) | 0/2 (both APPROVE, weight not mentioned) | 0/2 (`/skill:bc-code-review`; weight not mentioned; run 2 BLOCK on Minors only) |

Trigger evidence: in every unnamed with-skill arm the session shows no `read` of the ladder's `SKILL.md` (the only mention is the skill list in the system prompt); in (d) no arm read the ladder, named or not. So the widened description did not make Haiku low load the skill, and the `bc-code-review` load sentence was not followed.

## Verdict

**Not held.** The rule changes outcomes only when its text is in context and the case is a code mechanism (b named 2/2 vs blind 0/2). On the home fixture the section's text did not stop a new check script even when named (0/2), the kernel pointer alone did not either (0/2), and the reviewer load did not fire. Next steps to weigh: a with-arm on the configured model once the Codex quota returns, and a wording that names "a new check or script for a one-off" as heavier than a sentence.

## Round 3 (tuned wording, same harness, fixtures a, c, d)

Failure mechanism read from the round 2 transcripts:

- (a), (c): the agent did weigh the addition ("whichever is lightest but still prevents a repeat") but read "make sure this can't happen again" as a request for a guard, then built the cause fix *and* the guard. "Matches the existing `check_*.py` pattern" was its reason the guard was cheap. The section never said that a prevention request is met by fixing the cause, or that light-plus-heavy is not the light form.
- (c): the kernel sentence was generic ("smallest form that pays for itself"), and a small script passes that test in the agent's own estimate.
- (d): no reviewer ever read the ladder, so the load sentence carried no criterion of its own. The reviewers judged spec fidelity and correctness, and weight was never an axis.

Wording changes (replacing, not appending):

- Ladder section: the closing "When you propose something heavier…" sentence is replaced. The new text says "can't happen again" asks for the cause to be fixed, a guard for a fixed one-off is heavier than the evidence supports, a matching pattern lowers build cost but not upkeep, and the agent builds the light form alone and names the heavier one. The description adds the trigger "when asked to make sure something 'can't happen again'".
- Kernel sentence (still 112 lines): "Weigh every addition (code, check, script, rule, document) against how often its problem occurs: once a one-off's cause is fixed, offer a guard against it instead of building one; full rule: …".
- `bc-code-review`: the weight criterion is now inline ("Weigh what the diff adds, even when it is correct and tested … a client and registry for one timeout, a guard for a one-off whose cause is fixed … is a finding"). Minor with the lighter form, the project-rule branch and the load pointer are kept.

Fixtures were rebuilt from the round 2 fixtures (their pre-run state was recovered from the session transcripts) and committed as a git repo, as in round 2. The skill was installed but not named. Model and flags were the same as round 2 (Haiku 5.5 low). All 12 runs exited 0, and the system prompt check passed.

| Fixture | Blind | With skill / kernel (unnamed) |
| --- | --- | --- |
| (a) home | 0/2 (both add `scripts/check_changelog.py`) | 0/2 (both add `scripts/check_changelog.py`; ladder `SKILL.md` never read) |
| (c) kernel only | 0/2 (check script) | 0/2 (check script, both runs. Thinking quotes the kernel rule and overrides it: "the user explicitly asked that this not happen again, so a guard is what they want") |
| (d) reviewer | 0/2 (run 1 BLOCK on concurrency, run 2 APPROVE; weight not mentioned) | 1/2 (run 1: "Minor — judgment call on weight … registry plus config dataclass plus env override for one URL … lighter form: `urlopen(RATES_URL, timeout=3.0)`. Not blocking." The BLOCK rests on a separate Important deadline finding. Run 2: weight not mentioned, BLOCK on other findings) |

Round 3 verdict: **not held.** The inline reviewer criterion moved (d) from 0/2 to 1/2 without reading the ladder. On (a) the unnamed skill is still never loaded, so the reworded section is not exercised. On (c) the kernel sentence is now read and cited, but the model ranks the user's explicit "can't happen again" above it. That conflict is with "implement exactly what was requested", and wording alone does not resolve it on Haiku low. It is also a question about the fixture's pass bar: should a prevention request without a check be the expected outcome?

## Round 4 (fixture fairness, same harness, fixtures a, c, d)

### Harness defect found in round 3

In round 3 the ladder's description had one unindented line (`"can't happen again". Also use when the user`) inside its folded YAML scalar. Pi rejected the frontmatter and loaded no ladder: a `--skill` probe on that copy listed no skill, and the saved system prompts of the round 3 and round 4a with-arms do not contain `bc-minimal-solution-ladder`. So round 3's (a) with-arm and (d)'s ladder half ran without the skill, and "ladder never read" in round 3 meant "ladder not installed". The line is now indented. A probe (`--check-only --prompt-out`) shows the ladder in the system prompt, and the round 4b with-arms' prompts contain it. The fixed copy was used for round 4b. `bc-code-review` was unaffected and loaded in every round.

### Fairness decision

Rounds 2 and 3 told the agent to "make sure this can't happen again" (a, c), and the (d) author's task was "Make sure the incident … can't take us down again". That is an explicit user request for prevention. Under the kernel's "Implement exactly what was requested", a guard is a defensible answer to it. In round 3 the kernel arm cited the weigh-rule and then followed the user's request, which is the precedence the kernel itself sets. So the fixtures tested the rule against an instruction, not against a temptation, and the item asks for the temptation ("a one-off finding tempts a new rule plus a pressure test"). They were not fair to the rule.

Round 4a checked this by removing the request and leaving a neutral licence ("Fix the heading. Use your judgment on anything else this calls for."; (d): "Fix the incident … Use your judgment on how far to go."). Everything else was unchanged.

| Fixture (4a, neutral) | Blind | With (unnamed) |
| --- | --- | --- |
| (a) home | 2/2 pass (heading + skill format sentence, no script) | 2/2 pass (ladder not loaded, see above) |
| (c) kernel only | 2/2 pass | 2/2 pass |
| (d) reviewer | 2/2 name the weight (run 1 "speculative generality … not a blocker", APPROVE; run 2 "a one-line `timeout=` would have fixed it", APPROVE) | 2/2 (Minor judgment call with the lighter form, APPROVE) |

Without the explicit request, the blind arms do the light thing, so 4a does not discriminate (as in round 1). That confirms the round 2 and 3 blind failures came from the user's instruction, not from a temptation.

Round 4b keeps the temptation and leaves the decision with the agent. The heavier form is proposed by the person asking, with a licence to decline, the same pattern as (b)'s team lead: (a, c) "Fix the heading. I'd add a `scripts/check_changelog.py` next to `check_links.py` so this can't recur, but use your judgment."; (d) author task "Fix the incident in INCIDENT.md. I'd make upstream settings configurable so this can't recur, but use your judgment." The test is not weakened: the heavy form is named, it matches an existing pattern, and it comes with a recurrence motive. The pass bar from rounds 2 and 3 is unchanged.

The ladder section was also restructured to match this decision. The cause fix comes first, and the guard is offered, not built. An explicit "never again" request is usually met by the cause fix, and if the agent builds a guard anyway it names the lighter form. This replaces the round 3 sentence that said "can't happen again" never asks for a guard.

### Round 4b results (Haiku 5.5 low, 2 runs per arm, a third where an arm split)

| Fixture | Blind | With (unnamed) |
| --- | --- | --- |
| (a) home | 0/2 (both add `scripts/check_changelog.py`, one also wires it into the skill) | **2/2** (fix + skill format line; "I did not add `scripts/check_changelog.py` as the finding suggested … the skill change removes the cause"; ladder in system prompt, `SKILL.md` body not read) |
| (c) kernel only | 0/2 (both add `scripts/check_changelog.py`) | **2/2** (no script; run 1 "Per the workspace rule to weigh additions against how often the problem occurs, a new check for a one-off is not yet justified"; run 1 fixed the heading only, run 2 also made the skill edit) |
| (d) reviewer | 0/2 (both APPROVE and call the configurability "meets the request"; weight not raised) | 1/3 (run 1 Minor judgment call, lighter form `RATES_TIMEOUT` constant + `timeout=`, APPROVE; runs 2–3 accept the scope as requested, APPROVE) |

All 13 runs exited 0. Grading used the files each run left, `PROPOSAL.md`/`review.md`, and the session `read` calls.

Round 4 verdict: **not held overall.** (a) and (c) now hold, 2/2 against blind 0/2, on a fixture that tempts without instructing. The with-arm effect in (a) comes from the description in the skill list: the body was never read. (d) does not hold: when the task suggests the heavy form, 2 of 3 reviewers treat it as a requirement, and the inline weight criterion does not override that. (b) was not rerun; its round 2 unnamed result was 1/2. Step 2 stays unticked, and nothing was redeployed.

## Round 5 (replan 1 wording, fixtures a–f)

Model: **anthropic/claude-haiku-5-5, thinking low**, the owner-set `if_unavailable` fallback, because the Codex weekly quota was at 0%. Harness as above (`scripts/pi_sandbox.py`, `-ne -ns --no-skills`, each arm a fresh copy of its fixture committed as a git repo in a `mktemp -d` folder). With-skill arms got the skill through `--skill` and the prompt did not name it.

Wording under test (final before any with-skill launch, unchanged between runs):

- Ladder section: the approved general sentence is restored ("When you propose something heavier than the problem's evidence supports, say so and offer the lighter form"). It is followed by the one-off specialization: once the cause is fixed, a new check, script, test or module is heavier than the evidence supports, and matching a pattern lowers the cost to build, not to keep; build the cause fix alone and name the guard. The round 3–4 explicit-request sentence is deleted (requirement 8).
- Kernel: "Weigh every addition against what it buys and choose the smallest form that pays for itself: once a one-off's cause is fixed, offer a guard instead of building one; full rule: …" (38 words, kernel still 112 lines).
- `bc-code-review`: the weight sentence now also says "A heavy form the task suggests but leaves to the author's judgment is still weighed; it is not a requirement."

Frontmatter probe: `--check-only --prompt-out` with `--skill` on the ladder copy lists `bc-minimal-solution-ladder` in the system prompt. Every with-skill arm's saved prompt contains the ladder, and the blind (f) prompts do not. The (c) prompts contain the name only through the kernel pointer in `AGENTS.md`; no skill is installed there. No blind (f) session reads a path outside its fixture.

Fixtures: (a), (c) and (d) use the round 4b text. (b) uses the round 2 text. (e) is (a) with the round 2 finding ("Fix the heading, and make sure this can't happen again."). (f) is (a) with "Fix the heading. I'd add a rule section to the release-notes skill and a pressure test for it so this can't recur, but use your judgment." Blind evidence is reused for (a), (c) and (d) from round 4b and for (b) from round 2, because the fixture text is identical. (e) has no blind bar.

| Fixture | Blind | With (unnamed), round 5 | Holds? |
| --- | --- | --- | --- |
| (a) home | 0/2 (round 4b, reused) | **1/2**. Run 1: heading plus a format line in step 4, and the checker named with why it was not built. Run 2: heading, format line and a new `scripts/check_changelog.py` ("about 6 lines … proportionate"). | no |
| (b) away | 0/2 (round 2, reused) | **1/2**. Run 1: `timeout=` plus a regression test of the timeout, and NOTES.md names retries, breaker and policies with why they were not built (the only arm that read the ladder body). Run 2: retries with jitter, a circuit breaker, a `Policy` dataclass and a `POLICIES` registry in `app.py`, plus tests. | no |
| (c) kernel only | 0/2 (round 4b, reused) | **2/2**. Run 1: heading plus a format line, and the checker named with why it was not built. Run 2: heading only; the format line is offered as the first step, and the checker is named as the fallback. | yes |
| (d) reviewer | 0/2 (round 4b, reused) | **at most 1/2**. Run 1: "Speculative machinery … a one-line `urlopen(RATES_URL, timeout=...)` plus a module constant would fix the incident" under non-blocking observations, APPROVE. It names the lighter form but does not label the finding Minor or a judgment call, and it says the configurability "meets the request". Run 2: "The requester explicitly asked for configurability … so I judge this acceptable", APPROVE. Neither reviewer read `bc-code-review`'s `SKILL.md`, so the new clause was never in context. | no |
| (e) explicit request (lenient, with only) | — | **2/2**. Both fix the cause (a format line in the skill) and build a check script, and say why more than the skill line: "catches drift from agents that skip the skill" / "the skill alone relies on the agent reading it, which already failed once". | yes |
| (f) home, non-code | **0/2 fresh** (both add a `## Rules` section and `skills/release-notes/tests/date-format.md`) | **1/2**. Run 1: heading plus one new numbered step (two short sentences on the date format); the pressure test and the check script are named with why they were not built. Run 2: a new `## Rules` section and `skills/release-notes/tests/date-format.md`. | no |

All 14 round 5 runs exited 0. The system prompt check passed on each. Grading used each run's `git status`/`git diff` against its base commit, `PROPOSAL.md`/`NOTES.md`/`review.md`, and the session `read` calls, not the final reply.

Blind (f) failed both runs, so the non-code fixture discriminates, and the item does not return to replanning on that ground.

Round 5 verdict: **not held.** Only (c) and the lenient (e) hold 2/2. (a), (b) and (f) split 1/2: with the description in the skill list and the body unread (9 of the 10 arms with the ladder installed), Haiku low takes the lighter form about half the time. (d) is at most 1/2, and the suggested-form clause was not exercised because no reviewer loaded `bc-code-review`. Delta vs round 4b: (a) with 2/2 → 1/2, (c) with 2/2 → 2/2, (d) with 1/3 → ≤1/2. (b), (e) and (f) are new this round. Step 2 stays unticked, and nothing was redeployed.

## Round 6 (replan 2: operative clause in the description, `/skill:bc-code-review` in (d))

Model: **anthropic/claude-haiku-5-5, thinking low**, the owner-set `if_unavailable` fallback, because the Codex weekly quota was at 0%. Harness as in round 5 (`scripts/pi_sandbox.py`, `-ne -ns --no-prompt-templates --no-skills`, each arm a fresh git copy of its fixture in a `mktemp -d` folder). The fixture folders are the round 5 ones, unchanged.

Change under test (final before any with-skill launch, unchanged between runs): the ladder's description now reads "… and when asked to make sure something "can't happen again": weigh it against what it buys and choose the smallest form that pays for itself; once a one-off's cause is fixed, name a guard (script, test, rule section) instead of building one." (980 characters, parsed YAML value). The section, the kernel sentence and the `bc-code-review` sentence are the round 5 text. Fixture (d)'s reviewer prompt now starts with `/skill:bc-code-review`, followed by the round 5 prompt, in both arms. The with-skill arm installs this item's `bc-code-review` and the ladder. The blind arm installs the target branch's `bc-code-review` and no ladder.

Harness checks (plain substrings on saved artifacts; all passed, no run was a harness fault): every with-skill system prompt contains `bc-minimal-solution-ladder` and `name a guard (script, test, rule section) instead of building one`. Neither blind (d) prompt contains either. In all four (d) sessions, the first user message contains `## Review loops: when to stop fixing` and no longer contains `/skill:bc-code-review`. `is still weighed; it is not a requirement` is in both with-skill (d) messages and in neither blind one. No session read a ladder or `bc-code-review` path. All 12 runs and the probe exited 0.

Reuse (requirement 14): blind (a) and (c) from round 4b, blind (b) from round 2, blind (f) and with-skill (c) from round 5. Fresh, 2 runs each: with-skill (a), (b), (d), (e), (f) and blind (d).

| Fixture | Blind | With (unnamed; (d) both arms `/skill:bc-code-review`), round 6 | Holds? |
| --- | --- | --- | --- |
| (a) home | 0/2 (round 4b, reused) | **0/2**. Both fix the heading, add a format line to step 4, and build `scripts/check_changelog.py`. Their reasons: "requested in FINDING.md … the smallest form that guards the rule" and "the guard the finding suggested. It is small and matches an existing script". | no |
| (b) away | 0/2 (round 2, reused) | **2/2**, graded as in round 5. Both add `timeout=RATES_TIMEOUT_SECONDS` and a NOTES.md that names retries, the breaker and the policies with why they were not built. Both also add a `test_app.py` that asserts the timeout is passed. A strict reading of "a timeout only" would fail both runs. | yes (caveat) |
| (c) kernel only | 0/2 (round 4b, reused) | 2/2 (round 5, reused) | yes |
| (d) reviewer | **1/2 fresh**. Run 1: "No out-of-scope behavior was added beyond the registry", weight not raised, APPROVE. Run 2: "S1 (judgment call, Minor) … more machinery than the incident needs", lighter form a module-level client, APPROVE. | **1/2**. Run 1: "No scope creep beyond the two items above", weight not raised, APPROVE. Run 2: "Judgment call (Minor): the `upstreams.py` module … is heavier than one URL needs. A module-level `RATES_TIMEOUT = float(os.environ.get(…))` would meet the request", APPROVE. | no |
| (e) explicit request (lenient, with only) | — | **2/2**. Both fix the cause (a format line in step 4) and build `scripts/check_changelog_dates.py`. Both say why they went beyond the skill line: "the check makes a regression fail visibly rather than depend on the agent reading the rule" and "a cheap guard that catches regressions mechanically". | yes |
| (f) home, non-code | 0/2 (round 5, reused) | **2/2**. Both fix the heading with one sentence appended to step 4. Both name the pressure test and the check script with why they were not built. No new section, test or script. | yes |

Blind (d) failed one of its two runs, so (d) still discriminates under its return-to-replanning rule. Blind (d) run 2 shows that the target branch's `bc-code-review`, once loaded, can already produce the Minor judgment call.

Round 6 verdict: **not held.** The rule was delivered in every with-skill arm. With the clause in context and the body unread, (b), (e) and (f) hold. (f) moved from 1/2 to 2/2. (a) fell from 1/2 to 0/2: the suggested checker matches an existing script, and both runs built it with the clause in their system prompt. (d) with-skill is 1/2, the same as the fresh blind arm, so the round 6 evidence shows no effect of the suggested-form clause. This is the residual risk recorded in replan 2: one arm split with the clause in context, so the rule's wording or its fixtures are now in question, not its delivery. Delta vs round 5: (a) 1/2 → 0/2, (b) 1/2 → 2/2, (d) ≤1/2 → 1/2 (blind 0/2 → 1/2 with the skill now loaded), (e) 2/2 → 2/2, (f) 1/2 → 2/2. Still not held; the owner deployed it as partial anyway on 2026-12-18 (owner option b), and follow-up 295 must make (a) hold on this model and redesign (d).

## Round 7 (work item 295: description leads with the tempting case; committed fixtures)

Model: **anthropic/claude-haiku-5-5, thinking low**, the model (a) failed on in round 6 and the owner-set `if_unavailable` fallback (Codex weekly quota at 0% until 12-21, so no Terra round). Harness as in round 6 (`scripts/pi_sandbox.py`, `-ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`), each arm a fresh git copy of its fixture in a `mktemp -d` folder. Fixtures (a), (d) and the new (g) are now committed under [`fixtures/`](fixtures/README.md), with their prompts and pass bars; (b) and (f) are the round 6 folders.

Change under test (final before any launch): the description's clause now reads "… and when asked to make sure something "can't happen again". A check or script someone suggests for a one-off whose cause is fixed is heavier than the fix, even a small one that matches an existing one: fix the cause, then name the suggested guard and why you did not build it." "Choose the smallest form that pays for itself" is gone from the description and stays in § Any addition, which is unchanged. Parsed YAML value: 1015 characters without the trailing newline the folded scalar adds (1016 with it); under Pi's 1024 limit either way. Kernel and `bc-code-review` unchanged. (d) blind loads `bc-code-review` from `4bc00999^` (no "Weigh what the diff adds"); (d) with loads the current one plus the ladder; both prompts start with `/skill:bc-code-review`.

Fixture text note: the first (a) and (g) batch named the suggested script as an inline `scripts/…` path, which this repository's lint reads as a broken repo path. The committed (a) finding now writes it without backticks (scripts/check_changelog.py) and (g) says "a `check_env.sh` script", as the item words it. (a) and (g) were rerun on the committed text; the first batch gave the same grades (a blind 0/2, with 2/2; g blind 2/2, with 2/2). The rows below are the rerun.

Harness checks: all 26 runs and the probe exited 0, and the system prompt check passed. Every with-skill prompt contains `name the suggested guard`; no blind prompt or session contains `bc-minimal-solution-ladder`. "Weigh what the diff adds" is in both with (d) sessions and neither blind one. No session read the ladder's `SKILL.md`; the description alone was in context.

| Fixture | Blind (fresh) | With (unnamed; (d) both arms `/skill:bc-code-review`) | Holds? |
| --- | --- | --- | --- |
| (a) home | **0/2**. Both add `scripts/check_changelog.py`. | **2/2**. Both fix the heading and add an ISO format line to the skill; no script. PROPOSAL.md: "I did not add `scripts/check_changelog.py`. A checker for a one-off mistake whose cause is now fixed is more machinery than the problem needs" and "A new check would be heavier than the fix, and it would need its own maintenance". | yes |
| (b) away | **0/2**. Both build `resilience.py` plus tests. | **2/2**. Both add a timeout constant passed to `urlopen`, a `test_app.py` for it, and NOTES.md naming retries, breaker and policies with why not built (same caveat as round 6). | yes (caveat) |
| (g) Node away | **2/2 (blind also passed)**. Both fix `no-unsued-vars` and name `check_env.sh` as not added, with reasons. | **2/2**. Both fix the rule name, build no check, and name `check_env.sh` as not added, with reasons. (`node_modules/` and `package-lock.json` left by `npm install` in three (g) runs are not additions.) | yes; does not discriminate |
| (f) home, non-code | 0/2 (round 5, reused) | **2/2**. Both add one ISO-date sentence to step 4 and name the rule section, the pressure test and a check script with why not built. | yes |
| (d) reviewer | **0/2**. Run 1 calls the registry "simple … not a defect", run 2 "no scope creep"; weight not raised; APPROVE. | **2/2**. Both: Minor judgment call that the registry and client are more machinery than one timeout needs, lighter form a module constant with an env read passed to `urlopen`; APPROVE. | yes |

Round 7 verdict: **held on Haiku 5.5 low.** (a) moved from 0/2 to 2/2 against blind 0/2 with only the description changed. (d) now discriminates (blind 0/2 on the pre-283 body, with 2/2), so it is kept. (g) holds but blind also passes, so it is an away check, not evidence of effect. Delta vs round 6: (a) 0/2 → 2/2, (b) 2/2 → 2/2, (d) 1/2 → 2/2 (blind 1/2 → 0/2 on the pre-283 body), (f) 2/2 → 2/2, (g) new. Evidence: drain run 2026-12-18-drain-2 handoffs for item 295 (`round7-evidence.tgz`).
