# Safety checks fail when they should

Why: the 2026-12-26 repository report reproduced checks that pass on a broken input: the personal-terms commit check, the fresh-checkout check and the release checks. It also found that regenerating relationship pages deletes a file outside the repository through a linked folder.
Done when: each broken input under Requirements makes its check fail, and page regeneration never writes or deletes outside the repository.
Stage: now
Blocked by: nothing
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: bug
Source: repository report 2026-12-26
Planned: directly by the driver 2026-12-26
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: wrong passes in existing checks → correct each condition in place, with one regression test each. Rejected: a shared "safe check" helper, new scripts
State model: none, every check reads its input once and stores nothing
Plan review: none: small fixes with a reproduction each; the diff gets an independent review

## Requirements

1. `relationships.write_views` refuses a view path that is a link, or whose concept folder is a link, before it changes anything. It names the path.
2. The staged personal-terms check covers a link replaced by a regular file (Git type change `T`).
3. In the commit hook, a list that cannot be scanned (invalid pattern, unreadable list) stops the commit and says why. A missing list still skips the check. Valid entries in a list with one invalid pattern are still checked. The release check keeps its behaviour.
4. `scripts/portability-check.py` fails when lint exits non-zero without printing an `ERROR` line, and shows the end of its output.
5. `scripts/body_freshness.py` counts only regular files that Git tracks as test evidence.
6. `scripts/release_check.py` ignores example entries inside an indented code fence.
7. The negative install probe in `.github/workflows/gate.yml` passes only when the check fails because the dropped skill is missing, not on a timeout or a setup failure.
8. The introduction that `lint.py --write-status` writes to `docs/status.md` says that "partial" covers failed checks as well as checks never run.

Out of scope: deploy, README and work scripts.

## Steps

- [x] **Each broken input fails its check**. Done when: a test for each requirement fails on the old code for the reason it names and passes on the new code; lint and the affected tests pass.

## Outcome

The safety checks named above now fail on each broken input, and page regeneration stays inside the repository (`33edef9e`, `0148e0f5`). Each new test was seen failing on the old code first. The review found one missed name pattern, which is fixed. Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 7h 3m active, 121.7M tokens, $110.35 (estimated; pi 37 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
