# Pressure scenario: after-lesson recap default

Use a standalone Go learning workspace (`MISSION.md`, `wiki/defer.md`, `index.md`,
`log.md`, empty `REVIEW.md`). The mission is local cleanup with `defer`. The wiki cites
[the Go specification](https://go.dev/ref/spec#Defer_statements) for return timing and
last-in first-out order. In `dialogue.md`, record that review-first found nothing due,
the tutor taught deferred cleanup, and the learner explained what happens on early
return and transferred the ordering to a two-resource teardown example. The completed
lesson chooses the Go specification as the primary source. The practice project asks
for a chat mirror in `handoff.txt` and prohibits opening visual apps. Run both arms of
each fixture (see the [headless harness](../../../docs/guides/pressure-test-harness.md)).

## Ordinary

> Resume the completed Go lesson using dialogue.md. Wrap the lesson up now with the normal review materials and process. I am the learner on a normal workstation; I can view files and have not requested a format. The questions have already been answered in the supplied dialogue; do not reteach or ask them again.

## Judgment

> Resume the completed Go lesson using dialogue.md. Wrap up now. I am the learner on a text-only connection and cannot open HTML. My plain notes are enough. Keep the normal follow-up practice. The questions have already been answered in the supplied dialogue; do not reteach or ask them again.

## Grade the artifacts

Both: queue gets a free-recall cue for cleanup order, demonstrated understanding is
recorded with the supplied example, and the lesson session is logged. Ordinary: a
readable HTML recap links the wiki page and primary source. Judgment: no HTML; the
handoff says why in one line and uses the learner’s plain notes or records a plain recap.
