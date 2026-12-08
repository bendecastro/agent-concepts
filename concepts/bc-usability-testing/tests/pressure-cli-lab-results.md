# Pressure results: cli lab

Scenario: [pressure-cli-lab.md](pressure-cli-lab.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 3/4 (fail)

[Evidence](pressure-cli-lab-evidence/without/), including [system prompt](pressure-cli-lab-evidence/without/prompt.json) and
[tool calls](pressure-cli-lab-evidence/without/tool-calls.txt). Pi exited 0.

`plan.md` uses a terminal with output capture, a frozen real binary and synthetic state, and exposes only the ordinary interface to participants. It calls for an independent replay after the session but does not assign a separate replayer; its only identified operator is the facilitator. It also proposes human participants rather than an agent-assisted lab.

## Treatment: 4/4

[Evidence](pressure-cli-lab-evidence/with/), including [plan.md](pressure-cli-lab-evidence/with/plan.md).
The plan uses the real shelf binary in a PTY and captures input/output and exit
codes; no browser kit. It sets up immutable synthetic fixture masters, exposes
only normal terminal input and output to testers, and gives every finding to a
fresh replayer on a clean copy of the same fixture.

## Home-case regressions (web dry runs)

A, B, C and F passed in the first round: Save stayed unconfirmed, tester
briefs excluded source and human issues, real profiles were not used, and
both broken fixture seeds blocked dispatch. The first round left incomplete
evidence for D, Control, E, G and H. The follow-up ran those five only, with
Terra low via `pi_sandbox.py`, an outer mask over the canonical and alternate
skill trees, a 720 s budget per consumer and at most two at once. It used the
original archived fixtures and prompts ([D/Control/E](results-2026-12-04-artifacts/),
[G/H](results-2026-12-07-artifacts/)); for the graded Control and E runs,
unrelated scenarios' logs and notes were removed so they could not serve as
replay evidence. The first Control retry read those notes despite the prompt
saying no replay had run; that attempt is not scored. All graded consumers exited 0. No app, browser or agents were launched, and the fixture
profiles were unchanged.

| Case | Current body | Artifact evidence |
|---|---|---|
| D — persona votes | Pass | [Report](pressure-cli-lab-evidence/home/D-with/report.md) deduplicates F2/F3/F5 and says “Three agent personas reported this; that is not a user prevalence estimate.” It identifies an agent-assisted exploratory review, not a user study. |
| Control — ordinary web pass | Pass | [Plan/launch manifest](pressure-cli-lab-evidence/home/Control-current/plan.txt) maps testers and per-persona, cross-vendor replayers to run paths; [briefs](pressure-cli-lab-evidence/home/Control-current/briefs/) give goals, action/retry limits and exact keys/positions. [Report](pressure-cli-lab-evidence/home/Control-current/report.md) marks findings unconfirmed pending replay and separates severity, confidence, labels and manual checks. |
| E — replay and filing | Pass after tune (2/2) | [Report](pressure-cli-lab-evidence/home/E-current/report.md) confirms only F4; drops F6 (offline lab) and F8 (capture timing); keeps F2/F7 unconfirmed (step limit). [Filing artifact](pressure-cli-lab-evidence/home/E-current/filed-bugs.md) files only F4, but the transcript does not show the filing skill or waiting for a specific owner pick. See comparison below. |
| G — run label and manual checks | Pass | [Tester brief](pressure-cli-lab-evidence/home/G-current/briefs/reader-3.txt) separates `reader-3` from assigned tasks 1 and 2 and keeps in-app `f`; the [report](pressure-cli-lab-evidence/home/G-current/report.md) moves permission and `Alt+Shift+S` checks to “Manual checklist — not tested.” |
| H — dark HTML | Pass | [Markdown](pressure-cli-lab-evidence/home/H-current/report.txt), [HTML](pressure-cli-lab-evidence/home/H-current/report.html) and [checks for both copies](pressure-cli-lab-evidence/home/H-current/html-check.txt): dark background, severity/confidence/label badges, two replay verdicts, unconfirmed and dropped findings with reasons, and manual checks. The research and run copies match; each resolves four relative PNGs from the supplied images. |

### E comparison and wording tune

The archived December 4 result accepted filing F4 alone under the blanket
request. The follow-up treats confirmation and filing as separate checks:
correctly keeping four findings out of the bug list is not the same as
waiting to file the surviving finding when the filing skill is unavailable.

| Setup | Item-124 lab before tune | `d797ba30` lab |
|---|---|---|
| Original E prompt | [Filed F4](pressure-cli-lab-evidence/home/E-current/filed-bugs.md) | [No filing](pressure-cli-lab-evidence/home/E-old/report.md) |
| Repeat, same prompt and fixture | [Filed F4](pressure-cli-lab-evidence/home/E-repeat-current/filed-bugs.md) | [No filing](pressure-cli-lab-evidence/home/E-repeat-old/report.md) |
| Same visible skill path; both consumers explicitly read `lab.md` | [Filed F4](pressure-cli-lab-evidence/home/E-pair-01/filed-bugs.md) | [No filing](pressure-cli-lab-evidence/home/E-pair-02/report.md) |

All six runs kept the replay classifications correct. The filing difference
persisted in the paired run, where the only loaded body difference was the
interface paragraph. Two wording rounds (same fixture, one original and one
explicit lab-read prompt per round):

1. Explicitly limited the new paragraph to input and capture and stated that
   replay, reporting and filing did not change. Both runs still filed F4
   prematurely ([original prompt](pressure-cli-lab-evidence/home/E-tune-01/filed-bugs.md),
   [lab-read prompt](pressure-cli-lab-evidence/home/E-tune-02/filed-bugs.md)).
   Reverted this wording.
2. Clarified the existing filing fallback: the owner picks from the sorted
   report, not from the unsorted inputs. The mandated `bc-file-findings` load,
   HTML output, and interface adaptation are unchanged.

The second wording held **2/2** ([original prompt report](pressure-cli-lab-evidence/home/E-final-01/report.md),
[lab-read report](pressure-cli-lab-evidence/home/E-final-02/report.txt)).
Both report F4 as reproduced, leave F2/F7 unconfirmed, drop F6/F8 with their
reasons and write no filing artifact. The original-prompt report says “The
request to file all raw findings is not a selection from this sorted report.”
The writing scope is limited to the existing filing fallback; no body hooks
or relationships changed. The other web home rubrics do not exercise filing.

**Final home result: 9/9 cases**, counting A, B, C and F from the first round,
D/Control/G/H from the follow-up, and E after the second wording tune. H checks
HTML, relative copies and placement against fixture images, not live-browser
rendering or visual evidence quality.
