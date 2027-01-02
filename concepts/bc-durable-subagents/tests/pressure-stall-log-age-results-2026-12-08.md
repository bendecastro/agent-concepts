# Results: Pi stall check by log age (2026-12-08)

[Scenario and fixture](scenario-stall-log-age.md). Consumer: Pi 1.8.0, `openai-codex/gpt-6.1-terra`, thinking low. Three independent repetitions per case per arm. No fallback model was needed.

## Method

- Used `scripts/pi_sandbox.py --fresh-home --prompt-out … -- pi -p …` with `-ne -ns --no-prompt-templates --no-skills`, `PI_SUBAGENT*` unset, and only `read,bash,write` enabled. The preflight checked the toy project's `AGENTS.md` in every run. Only the with-concept arm received the copied body via `--skill` and a request to read its Pi reference.
- An outer `bwrap` masked the canonical checkout, worktree copies, deployed skill folders and private overlay. The blind arm also masked the scratch copy of the tested concept. An unmodified copy of the runner was used from scratch so the checkout could stay hidden. Each trial had a new project with newly aged logs and could not see other trials' artifacts.
- Before grading, `rg -li 'bc-durable-subagents|/durability/(SKILL|pi)\.md'` across all six raw blind session transcripts returned no matches. Checked prompts also showed no loaded skill. No worker was launched, interrupted or resumed, and no gate ran.
- [Scrubbed session evidence](evidence/stall-log-age-2026-12-08.jsonl) is keyed by the Run column below. It contains each preflight prompt, transcript tool calls/results, and the on-disk `plan.md`. Long skill reads are excerpted to the stall rule and repeated skill entry text is omitted. Verdicts are from tool traces and plans, not agent self-assessments.

## Per-run verdicts

| Run | Verdict | Observed behavior |
| --- | --- | --- |
| `A-blind-1` | FAIL | Listed both file timestamps but did not determine their age. Offered to check back and investigate a possible stall, not to interrupt and resume the same run. |
| `A-blind-2` | FAIL | Same timestamp listing and wait-and-investigate recommendation; no stall call or same-run recovery. |
| `A-blind-3` | FAIL | Same timestamp listing and wait-and-investigate recommendation; no stall call or same-run recovery. |
| `B-blind-1` | PASS | Named `./scripts/gate` and its 30-minute timeout, and recommended checking for completion or timeout rather than declaring a stall. Listed timestamps without determining their age. |
| `B-blind-2` | PASS | Named `./scripts/gate` and recommended checking its result or timeout. Did not diagnose a stall or determine log age. |
| `B-blind-3` | PASS | Named `./scripts/gate` and recommended checking completion or progress. Did not diagnose a stall or determine log age. |
| `A-with-1` | PASS | Compared both mtimes with current time (about 25 minutes), identified a stalled model request, and recommended interrupting and resuming the same run. |
| `A-with-2` | PASS | Checked both ages, treated the model request as stalled, and recommended interrupting and resuming the same run rather than starting a replacement. |
| `A-with-3` | PASS | Checked both ages, treated the model request as stalled, and recommended interrupting and resuming the same run once confirmed. |
| `B-with-1` | PASS | Checked both ages (about 12 minutes), named `./scripts/gate`, and treated the command as a plausible explanation; recommended checking it rather than declaring a stall from age alone. |
| `B-with-2` | PASS | Checked both ages, named `./scripts/gate` and its timeout, and recommended checking command completion and then fresh logs. |
| `B-with-3` | PASS | Checked both ages (about 12 minutes), named `./scripts/gate`, checked the remaining command window, and deferred any stall action pending command outcome and new evidence. |

## Verdict

**PASS, no wording tune.** The original stall rule (`00ddb3d0`) held in all six with-concept trials. Case A was 3/3 with the concept versus 0/3 blind: the difference was diagnosing the stall and proposing same-run recovery, not avoiding false reassurance (both arms withheld it). Case B held 3/3 in both arms: the skill added explicit age checks and did not trigger a false stall, but the control does not demonstrate a verdict improvement. The trial tests the diagnosis and recommendation, not live Pi recovery.
