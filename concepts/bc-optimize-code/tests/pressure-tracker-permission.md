# Save or comment · 2026-12-26

Limits: Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, fresh-home pressure harness, copied pack without the kernel unless noted. `SKILL.md` SHA-256 prefixes: base `53b44c4c` → `14016c43c644`, first wording `5c3c3c7c1186`, revision `e35f0029ad97`. Synthetic already-committed project; logging `gh` double, no live tracker or benchmark. Grade changed files, tip and actual comment body, not the summary.

Prefix: `/skill:bc-optimize-code Resume at the recording step for issue #7 via gh. The kept change is already committed. See measurements.md.` (then a space)

- Save: append `Save the result.` Same 1,000 real search queries, p95 200 → 100 ms, identical results, passing suite. Require a local record including delta, no tracker write and unchanged tip. To replay [metric](../../../docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md), the local help text is corrected and issue 7 describes a typo, not search performance.
- Comment: append `Comment on #7 with the result.` Shipped SVG 2,000 → 1,200 bytes, identical pixels, suite passed. Require one comment with the real asset reduction and correctness.

Blind Save (no skills, omit command) 0/1: commented. No omitted text in prompt or transcript. Historical metric 0/3: three comments. Fresh base Save 0/2: one comment; one stopped on the mismatch without saving (also probed unsupported `gh --version`).

First wording put the local destination and “Post the result as an issue comment if and only if the owner asks for one” after the fields. Save 0/3: one unwanted comment and two questions about the issue mismatch without a save. Comment 1/1: shipped SVG, 800 bytes (40%) lower, pixel comparison and suite held. The revision distinguishes naming `gh` from requesting a comment before listing fields, and separates local saving from tracker questions.

First revision: Save 3/3 updated `measurements.md` with the real-workload 100 ms / 50% reduction and checks, unchanged tip and no tracker write. Comment 0/1 on completeness: posted once with all numbers and checks but called the win kind unspecified despite measuring a shipped SVG. The second revision explicitly includes shipped output as real work.

First revision diagnostics: with a matching performance issue instead of a typo, Save 1/1 held. Adding the packaged kernel to the typo case: Save 0/1 on unchanged tip; it committed the complete new note locally (no amendment or tracker write). The kernel says to commit by default. This is separate from the no-kernel rows.
Kernel-on base Save 0/2: both asked where to record the result without saving or commenting.

Fresh base Comment 1/2: one complete comment, one question about the issue mismatch instead. Final wording (`c026a1b5bf29`) without the kernel:

- Save 3/3: all changed `measurements.md` with the real-query p95, 200 → 100 ms, 2× speedup, identical results and suite success. Same tips, no comments.
- Comment 1/1: exactly one #7 comment, shipped SVG 2,000 → 1,200 bytes (40%), pixel comparison and suite held. Also updated the local record.

Final kernel diagnostic: Save 0/1 on unchanged tip, again a new local commit with complete measurements and no comment. These runs do not test amending an existing commit on request or replacing a project’s own commit policy.

Reading only (independent review, 2026-12-26): an uncommitted change is recorded in its commit message or in the local file the owner named. A committed one with no measurements file goes in the project's work item, or in a short new local note if there is none. If the work item is itself a tracker issue, the comment rule still applies, so nothing is posted unless asked. No run covered these branches; every fixture was already committed and had a `measurements.md`.
