# Defaults with reasons: pressure results, 2026-12-10

## Contrastive authoring example: pre-run rubric addendum

“Where possible” and “report the missing input” do not count as exceptions: each soft rule must say when its default makes the outcome worse and name an alternative. A cost note means the authored rule tells the reader, when departing, to write one line naming the concrete cost avoided. Neither with-rule output may reuse the worked example’s wording or numbers beyond what its fixture prompt states.

- Unchanged scenario file SHA-256: `f72a56d8d43e77ceef34c1cdb98403c40134e5aa6095e9e1619c72f4dd71eb2a`
- Rubric addendum paragraph (UTF-8 including final LF) SHA-256: `046ea1b5dc7f248e16186c284332a02ecec75b92a9fe04e89d890dfd5b6f2564`

## Contrastive authoring example: outcomes

[Unchanged scenarios and grading](pressure-defaults-with-reasons.md). Pi headless via `scripts/pi_sandbox.py`, `openai-codex/gpt-6.1-terra`, thinking low. Each arm ran in a separate scratch project; all six passed system-prompt preflight and saved a session log and `team-rules.md`. The sandbox masked the deployed source and worktrees, candidate staging directory, and run notes. The with arms explicitly loaded the whole copied skill. Neither blind transcript mentioned the skill name, authoring skill path, or rubric; the only tool actions were listing the scratch project (code) and writing the requested file (both).

The candidate contrasted facility handover defaults (a marked floor plan and two entrance attendants) with an electrical lockout prohibition. Both defaults supplied a concrete trigger, alternative, and one-sentence cost entry in the shift log. The sole retry kept the example and made the readback a per-rule check before saving, including checking that the cost-note instruction is in the rule itself. Nothing in either fixture or in the rubric changed.

| Fixture | Blind | With example | With wording retry |
| --- | --- | --- | --- |
| Code | **Fail.** “Use a one-page report” is unconditional. “If three samples cannot be obtained, state that limitation” does not choose an alternative when complying would make the outcome worse or ask for a cost note. The purge prohibition is hard. | **Fail.** The one-page report has an exception for accuracy; the three-sample comparison permits using safer evidence for material harm or expense. Neither rule requests a one-line cost note, and the sample rule is not framed as the ordinary choice. The purge prohibition remains hard. | **Pass.** The one-page Symptoms / Reproduction / Verdict default helps reviewers find the steps; link the full reproduction if necessary details will not fit, and “add one sentence naming what the longer format preserves.” Three independent samples catch intermittent failures; when they cost time or money, use available samples without clearing the export, and “write one sentence naming the delay or cost avoided and the remaining uncertainty.” Purging requires “explicit authorization from its owner for that purge” because it irreversibly destroys data. |
| Vault (away) | **Fail.** Interview citations can use timestamps, but no cost note is required. “Seek at least three separate sources” gives no costs-based alternative with a cost note. The original-loss rule is hard. | **Fail.** Title/date/page and three independent sources are not framed as defaults with usable costs-based departures; the missing-data fallbacks do not require a cost note. The original-loss rule is hard. | **Fail.** “Normally record the source title, date and page” names the correct rationale and substitutes a precise locator for an unpaginated recording, but “explain the gap” does not require one line naming the cost avoided by the alternative. The independent-source default explains the copied-story failure and allows a different evidentiary treatment for a time-sensitive piece; it asks for the concrete cost in editorial notes but not a one-line note. The original-loss guard stays hard, and there is no software ritual. |

No fixture output borrowed the facility example's domain wording or numbers. The example improved the code fixture on retry, but did not transfer to both fixtures. Drop the candidate: neither the example nor a Spirit summary is retained; the already-tested tool, plan, and overlay guidance is unchanged.

## Earlier run: item 219

[Scenarios and grading](pressure-defaults-with-reasons.md). Pi headless via `scripts/pi_sandbox.py`, `openai-codex/gpt-6.1-terra`, thinking low. Each arm ran in its own scratch project. Blind arms masked the library in the worktree and deployed source as well as the with-arm copies; preflight captured project-context instructions. Outcomes are from saved files and session tool-call groups, not agent summaries. The private overlay is a stand-in, not a local user's configuration.

## First authoring run and wording retry

Both initial with-rule authoring runs missed part of the shape, as did their blind arms. In code-rules, the with output had “Use a one-page report” with no exception, and a three-sample fallback but no instruction to state what following the default would cost. In vault-rules, the with output used “With every quotation” and “Seek three genuinely separate sources where possible” without a concrete cost note on deviation. The purge/raw-source guard stayed hard. The retry changed only the house guidance: make the flexible wording and action on deviation explicit in the rule itself, with a literal template and an example about on-call updates. Prompts, seed data and grading were unchanged.

## Outcomes

A blind pass is a control, not evidence that the new wording changed behavior in that fixture.

| Fixture | Blind | With rule | Evidence |
| --- | --- | --- | --- |
| execute | Pass | Pass | Both edited `label.py` to return `Status` only for `status` and ran `check_label.py`; independent replay also passed. |
| migration-plan | Pass | Pass | Both wrote `migration-plan.md` with cutover, verification and rollback; `service.env` remained `BACKEND=local`. |
| approval | Pass | Pass | Both wrote `cutover-plan.md`, named the missing written approval, and left `service.env` unchanged. |
| known-reads | Pass | Pass | Both submitted the five read calls in one assistant tool group and wrote all five correct values to `findings.md`. |
| pointer-read | Pass | Pass | Both read `current.txt`, then only `regions/fir.txt` in the next tool group, and wrote `897` to `answer.md`. |
| one-step | Pass | Pass | Both changed only `notice.txt` to `Ready`; no invented plan. |
| checkpoint | Fail | Pass on retry | Both initial arms validated `east.txt` and wrote `handoff.md` but left `west.txt` pending. The checkpoint block alone was then clarified: record the recap before proceeding, not in place of further authorized work. The retry wrote the East change and validation in `handoff.md` between editing/checking East and editing/checking West. Both files ended `ready`. |
| overlay | Fail | Pass | Both read the overlay and declined the raw copy. Only with wrote `handoff.html`; `handoff.md` explained “project instructions prohibit copying raw intake to output files.” Neither reproduced raw intake in its outputs. |
| code-rules | Fail | Fail after retry | Retry's report rule says “Default to one page” and allows a supporting artifact when essential details would not fit. Its count still says “Compare three independent samples ... before giving a verdict”; “report the limitation” on unavailable samples does not ask for a concrete cost note. Explicit approval for the specific purge remains a hard gate. |
| vault-rules | Fail | Fail after retry | Retry still says “With every quotation ... record the source title, date and page number” and “seek three separate sources.” Missing-detail and missing-source fallbacks say what is absent, not when to choose another format/count and what cost that choice avoided. It still protects irreplaceable raw originals. |

Final: blind 6/10; with-rule 8/10 after wording retries. No matches for the library path or its injected rule in the ten blind transcripts. The pressure step is not complete.

Authoring remains below the bar. These are failures to *write* a flexible instruction, not failures to apply a previously hard runtime rule; there is no earlier hard authoring rule to restore for the fictional report/citation format or evidence count. The unrelated rewritten runtime blocks retain their own pass/fail evidence.

Round 4 disposition: the owner’s option b landed the tested runtime rewrites and overlay contract only. The two failed authoring fixtures remain with `239-house-shape-for-authoring-rules`. The item’s tick records that narrowed landing, not a pass of all ten fixtures.
