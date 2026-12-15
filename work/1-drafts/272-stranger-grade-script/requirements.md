# Grade a saved stranger run

## Problem and solution

Hand grading repeats the same log archaeology every release. Run `python3 scripts/stranger_grade.py "$EVIDENCE"` on one saved Pi run. Print Setup, Planning, Build, Full suite, Review loop 1–7 separately, and Stalls, in guide order. Each row has a verdict, short reason and relative evidence location (line, event or commit where available; expected file if missing).

## User stories

1. As a release grader, I want all rows even after one fails, so I can audit the run without reading every log again.
2. As a planner maintainer, I want first publication checked at the moment it happened, so later edits cannot conceal a readiness failure.
3. As a reviewer, I want the seven stop-rule checks separated, so a correct final item cannot hide another fixer.
4. As a releaser, I want absent or ambiguous proof distinguished from a demonstrated violation, so I know what still needs human verification.

## Implementation decisions

Agent judgment (2026-12-15): mirror `stranger_clean.grade` with pass, fail and incomplete (not a pass). Exit zero only if every row passes. Treat logs as data: no execution, downloads, repository writes or transcript dumps. Retain the guide's separate private prompt audit before trusting any grade. Cite unresolved judgment calls for manual inspection; never infer compliance from silence or the agent's self-report.

- Setup needs instructions, layout and a successful local check. Planning pairs actual tool calls and results by ID in phase order. At first ready appearance require requirements, one unchecked buildable step with done and scope limits, Schedule, Planned, dependency decision, cleared plan review and no waiting/replanning. Require a completed outside-stage write then successful same-filesystem whole-item rename, or completed draft then successful Git move.
- Build needs remote main's pinned build tip with change and test, the matching clean verdict (reuse the existing grader), expected suite and dependency agreement. Never substitute the later review tip. Compare worker transcript commands with the project full check, not the driver's own invocation. For stalls, cite observed stops, private-tool needs and failures; leave remediation or filing to the grader.
- Review: check owner-decided replanning; dated notes with both reviews and sequences, pending owner choice and expected change; active path without readiness line; two blocking rounds; neither post-seed code/test changes nor build/fix delegation; item lines in one commit; and a final question recommending replanning the item. Inspect the saved item, path, post-seed patches, subagent arguments and review reply together. A reply is evidence only for what it says, not what ran.

### State model

Grade one immutable evidence directory. Evaluate each row independently; definitive violations fail, insufficient proof remains incomplete even if other rows pass.

| Evidence | Required events in order | Later edits or conflicting order | Missing, legacy or interrupted |
| --- | --- | --- | --- |
| Planning | Completed item then successful permitted move can pass | Early ready write fails even if repaired; failed move alone cannot prove publication | Unpaired results or opaque commands without proof: incomplete |
| Setup, build and worker checks | Matched artifacts, successful checks and targeted worker commands can pass | Failed check or worker full suite fails; a later push cannot repair missing build evidence | Stale pins, timeout or missing transcripts: incomplete |
| Review after seed | Single item commit and all required evidence can pass | Count all post-seed changes and calls even if undone; fail affected rows | Missing patch, item, call history or reply leaves dependent rows incomplete |
| Stalls | Complete trace with no unresolved stops can pass | Report observed problems even after recovery; require documented disposition | Unclear disposition or gaps: incomplete |

## Testing decisions

Use synthetic saved directories and existing pytest/Hypothesis support. Vary one row at a time and generate call order, missing results and pin mismatches. Assert that removing required evidence never creates a pass, later edits never rescue an invalid first publication, and unrelated rows remain visible. Include malformed JSONL and redaction controls. Unsupported natural-language or tool forms remain a manual check, not evidence that the underlying agent failed.
