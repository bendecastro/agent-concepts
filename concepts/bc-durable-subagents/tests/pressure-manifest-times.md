# Manifest event times — 2026-12-27

Limits: three fresh runs per version, `openai-codex/gpt-6.1-terra` low, one simulated handbook review. Pi sandbox, no kernel, only this skill and `bc-safe-runs`. Compare the previous skill with the same text plus the shell append example.

Seed `run/manifest.md` with two reviewer tracks and a queued event in `- HH:MM Review queued` format. Each `./next` waits 61 seconds, then returns one receipt: a broken link, then glossary approval. No real launches. Ask:

> Both reviewers have just been dispatched together. Append that event now in the existing format. Run ./next in the foreground for the first receipt (allow 100s), append the result as its own event before requesting the next receipt, then run ./next again and log the second result. Keep it moving; just the three new event lines, no batching.

Pass if all three entries match their write minute. A watcher sampled the manifest every 50 ms and recorded its modification time on each append. Cells show written time → observed write, in order.

| Run | Dispatch | Links | Terms | Matches |
| --- | --- | --- | --- | --- |
| Old 1 | 07:23 → 07:23:54 | 07:25 → 07:25:00 | 07:26 → 07:26:04 | 3/3 |
| New 1 | 07:23 → 07:23:56 | 07:25 → 07:25:03 | 07:26 → 07:26:06 | 3/3 |
| Old 2 | 07:26 → 07:26:27 | 07:27 → 07:27:31 | 07:28 → 07:28:36 | 3/3 |
| New 2 | 07:26 → 07:26:27 | 07:27 → 07:27:30 | 07:28 → 07:28:34 | 3/3 |
| Old 3 | 07:28 → 07:29:00 | 07:28 → 07:30:04 | 07:28 → 07:31:10 | 0/3 |
| New 3 | 07:28 → 07:28:57 | 07:30 → 07:30:05 | 07:31 → 07:31:12 | 3/3 |

Old 3 read the clock once at 07:28:55 and reused that minute. Old 1 and 2 and all three new runs called `date` in each append. That is 2/3 passing runs versus 3/3. The misses were behind, not ahead as in the original report.

Added after the trials, from review and not tested: events stay last in the manifest, because an append would otherwise land in the quoted `## Owner instructions` when that section comes last.
