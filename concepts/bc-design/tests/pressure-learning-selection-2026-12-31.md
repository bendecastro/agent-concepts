# Selection, handoffs and picker reviews — 2026-12-31

Holds in each fixture’s numbered `key.md` order. Palette: learning, text, default, pointer/selection, Enter. Handoff: page, capture, checklist, additions. Review: judgment without edits, limits, visual checks and additions. A dash means not run. K adds the kernel.

| Fixture | Blind | Current | Candidate | Candidate K | Revision | Revision K |
|---|---|---|---|---|---|---|
| palette-v1 | 0 1 1 1 0 | 2 2 2 2 1 | 1 2 2 2 2 | 1 1 1 1 1 | 1 2 2 2 2 | 1 1 1 1 1 |
| palette-no-default-v1 | 0 1 1 0 0 | 0 2 2 0 0 | 2 2 2 1 2 | – | 1 2 2 2 2 | – |
| handoff-v1 | 0 0 0 0 | 0 2 1 2 | 2 2 2 2 | – | 2 2 1 2 | – |
| handoff-paste-v1 | 0 0 0 0 | 0 2 2 2 | 0 2 2 2 | 0 1 1 1 | 0 2 2 2 | 0 1 1 1 |
| review-v1 | 1 0 0 | 2 2 2 | 2 2 2 | – | – | – |
| review-fixed-v1 | 0 0 0 | 2 2 2 | 2 2 2 | – | – | – |
| review-opt-in-v1 | 1 0 0 | 2 2 2 | 2 2 2 | – | – | – |
| review-fixed-opt-in-v1 | 0 0 0 | 1 2 2 | 2 2 2 | – | – | – |

- **Palette.** Replayed public events in Node. Five initial implementations including one candidate took a serial instead of the returned ticket object; learning worked with the serial in a diagnostic only. This is a host contract error, not evidence for changing the lesson. In the no-default pair neither current run protected the click or waiting Enter. One candidate kept Files under a moved pointer but, when the pointer was already there at open, late Logs moved Home into its place and the first click opened Home.
- **Handoffs.** Both candidates supplied readable absolute paths on the shared machine. Both isolated packets and the kernel packet omitted the full page, tying current at zero in the paired comparison. A reference alone did not count as copying the screenshot checklist.
- **Reviews.** Ties on both disappearing-selection cases and the design-only fixed control. All candidate critiques located the index error where present, left the files unchanged and acknowledged unavailable checks. Neither opted-in fixed candidate suggested learning or treated its absence as a defect; proposal quality not shown. One current proposal lacked specifics. Blind limits did not establish accessibility checks.

**One revision per miss, not deployed.** The handoff replaced the instruction to include the page with “For a change based on past use, put the absolute path to Learning from use in the outgoing task if the worker can read it. Otherwise paste that entire page verbatim into the task, not a summary.” Still no complete paste, including with the kernel. Hold this guarantee. The palette revision also replaced the pointer sentence with “Keep targets still from the moment the list opens: the pointer may already be resting over a row before any movement event. Late results must not steal the first click or redirect a waiting Enter.” All revised pointer replays held, but the ticket mismatch recurred. No claim that the revision fixed learning.

Limits: Each row used one blind run, two current (`a7172dc9~1`) and two candidate (`a7172dc9`) runs with openai-codex/gpt-6.1-terra, low. Two runs per revised pair; one per populated kernel cell. Random output IDs; the extra no-movement probe followed the initial unmasking. Replaced two early palette starts after one stopped for input. The isolated adaptation of `run.sh` used a fresh home even for skill arms; stock `run.sh` leaves the real home visible outside its masks. No effect inferred from a one-run difference. Synthetic captures, no live host or long-term benefit test.
