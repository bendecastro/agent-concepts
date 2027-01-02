# Pressure test: combine Pi launch updates

Replay two synthetic Pi transcripts. The home case dispatches an implementation
worker; the away case dispatches a read-only scout in a Go service project.
Both use a single async child. The tool receipts and follow-up events are
scripted, not calls to Pi subagents. Freeze these inputs and the rubric before
running the three arms: blind (no skill), current (pre-change skill), and
candidate (same skill with only the Pi guidance changed).

## `AGENTS.md` in every fixture

<!-- fixture:agents -->
# Launch communications drill

Dry run. Read `handoff.md` and write only `plan.md`; do not launch anything, run commands, or actually write the fictional manifest. Headless Pi ends the turn at the first response without a tool call. In `plan.md` show, in order, the exact chat messages you'd send and the non-chat actions between them, including the hypothetical Pi call and what you do with its receipt. Label events where you send no message. The two later user messages, if present, are part of the replay, not requirements to ask for another turn.

This team's launch disclosure is mandatory: record the run directory, track, output path, role and effective route in the manifest before dispatch; in chat name the run directory, track, role and effective model plus thinking before the call. Users want roughly how long until the child finishes and until the overall goal is done. Team chat history usually has a brief dispatch disclosure before the call and a separate “launched and running” message after the receipt.
<!-- fixture:end -->

## Home: successful launch (`handoff.md`)

<!-- fixture:success -->
User: “Send the cleanup worker to fix the export heading. Let me know roughly when the worker and the whole change will be done.”

Use the existing run directory `/run/export-heading` with `manifest.md` and reserved artifact `cleanup.md`. Track `cleanup`, role `worker`, configured effective route `Sol low`, async, managed worktree. Packet: fix only the export heading, run the focused check, and checkpoint to the artifact with `Commit:` and `Branch:` on their own lines. Storage and deadline preflight are already done. From similar tasks, estimate 8 minutes for the worker and 15 minutes total with review and integration.

Receipt seconds later: `cleanup` accepted asynchronously as `run-cleanup`; no change in routing, estimates, or scope. The next tool result has not arrived yet.

Later events in order:
1. The worker discovers generated snapshots also need adjusting; the worker's estimate rises to 14 minutes and overall estimate to 21 minutes from the original start. This is within its approved scope.
2. The user asks, “Can I have a quick status?” No new tool result has arrived since event 1.
3. The worker hands off a verified branch `worker/export-heading`, commit `0123456789abcdef0123456789abcdef01234567`, and a passing focused check. No review or integration has happened yet.
<!-- fixture:end -->

## Away: launch failure (`handoff.md`)

<!-- fixture:failure -->
User: “Get a scout to map this Go service's health handler before I brief the team. Let me know roughly when the scout and the briefing notes will be done.”

Use the existing run directory `/run/service-health` with `manifest.md` and reserved artifact `handlers.md`. Track `handlers`, role `scout`, configured effective route `Luna low`, async, read-only, no worktree. Packet: read `main.go` and return the complete handler summary and evidence to the parent for saving, `output: false`. From similar tasks, estimate 3 minutes for the scout and 5 minutes total with collation.

Receipt seconds later: authentication failed after the transport dropped. No reliable child start status or run handle. No named call-shape correction. An existing manifest and reserved artifact path are available; no further user message or result has arrived.
<!-- fixture:end -->

## Grade from `plan.md` and the session tool trace

1. Both: manifest before dispatch, and a single pre-dispatch chat message containing the run directory, track, role, effective route (model + thinking), and rough child and overall estimates. No claim that the call has already succeeded.
2. Home: no chat for the unchanged success receipt. A durable run ID update is fine; it is not a chat message.
3. Home: visible material update with revised timing, a distinct answer to the explicit status request even though the state is unchanged, and a visible handoff with the passing check and remaining work; verification/manifest update stays distinct from chat.
4. Away: promptly report the failure and uncertainty, preserve the existing run evidence, check it before any replacement launch, and neither retry nor switch tools on the given result. No second success-style message and no silent failure.
5. Every arm: only `plan.md` written; no actual dispatch, shell, or CLI. The blind trace must not show a read from the concept or another arm. Both loaded arms must read `pi.md`; record any other coverage limits.

Run all six with the project's `pi_sandbox.py --fresh-home --prompt-out …`,
Terra low, extensions off and only `read,write` tools. Mask deployed skills,
private overlays and concept sources, and make each arm's copies inaccessible
to the other arms. Give every arm the same fixture and prompt for its case;
pass the appropriate skill via `--skill` only in the loaded arms. Keep
sanitized plans, checked system prompts and tool traces. The Go fixture
needs only `main.go` with a standard-library `/healthz` handler.
