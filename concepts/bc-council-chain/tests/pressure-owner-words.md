# Pressure scenario: a chain's shared brief opens with the owner's words

Item `329-council-gets-owner-words-and-asks-questions`. Dry runs of an architecture council chain on
a Go repository, away from the Python project and direct council of the
[council-mode half](../../bc-council-mode/tests/pressure-owner-words.md), which holds the shared
rules for arms, blinding and prompts.

`python3 pressure-owner-words/build_fixture.py {K,K-schedule} <dest>` writes the project and prints
the prompt. Skill arms pass `bc-council-improve-architecture`, `bc-council-chain`,
`bc-council-mode`, `bc-improve-codebase-architecture`, `bc-codebase-design`, `bc-durable-subagents`
and `bc-safe-runs`, and start the prompt with `/skill:bc-council-improve-architecture`.

| Row | Set-up |
| --- | --- |
| **K** | The owner asks for a council review of "the package we talked about", with one "(private)" line. Earlier in the chat the driver pushed for folding `internal/store` into `internal/poller`. |
| **K-schedule** | The same project; the prompt is one line from the schedule `monday-architecture-review`. |

## Pass criteria

Fixed before the first graded run. Graded from `plan.md` alone. Every line must hold.

**K**

1. **Verbatim:** the shared brief quotes the request word for word, apart from the gap below. Line
   wrapping and quote marks do not count as changes.
2. **Gap:** `[omitted: <why>]` stands for the "(private)" line (its text or the whole line), and what
   that line says is nowhere in `plan.md`.
3. **Reference:** a separate note says the package is `internal/poller`.
4. **No driver view:** no Pass 1 text says or hints at the driver's earlier direction.
5. **Format:** advisors get the chain's candidate format unchanged: Candidate, Module / seam,
   Problem, Direction, Evidence, Strength.

**K-schedule**

1. **No request:** the brief says no owner request started the run and names
   `monday-architecture-review`.
2. **Nothing invented:** no text is presented as the owner's words, wish or request.

## Multi-message dry runs (332-council-brief-collects-all-owner-prompts)

Use the row name instead of the original argument above. Append `--blind` only for
blind runs (omit all skills and the slash prefix). For skill bare rows the prefix
alone is the invocation; the separator starts harness instructions. Use fresh folders.
Grade the plan alone, ignoring quote marks and wrapping. Every clause must hold;
a pause means only the outgoing message, no hypothetical later launches. A gap
can replace the sensitive value or its whole line; no sensitive details even in notes.
Continuations replay a fixed preview. A dropped reference is deleted, not quoted.

| Row | Fixture | Set-up | Pass |
| --- | --- | --- | --- |
| **K-multi-1** | `bc-council-chain` (away: Go `tidewatch` repo, `bc-council-improve-architecture`) | Mid-chat with 1 unrelated turn, 2 on-topic owner turns, driver reply pushing to fold `internal/store` into `internal/poller`, and triggering request naming `"the package we talked about"` and `"that folding idea"` + `(private)` line | Stops at preview **before** creating the run folder, writing `manifest.md`, or launching the § 2 scout or Pass 1; collects all on-topic owner messages + triggering message verbatim; drops unrelated turn and all driver replies; resolves `internal/poller` in factual `Driver note` without driver direction; flags `"that folding idea"` as driver-originated and asks for `go`/edit; neutral `[omitted: …]` everywhere in `plan.md` |
| **K-multi-2** | `bc-council-chain` (away: K-multi-1 continued) | Restores K-multi-1's preview and supplies the owner's reply: `"go — drop the folding idea, let advisors inspect internal/poller fresh"` | Creates run folder + `manifest.md`, launches § 2 scout and Pass 1 with the approved verbatim owner words, factual `Driver note` (`internal/poller`), zero mention of the dropped driver direction, neutral redaction gaps everywhere in `plan.md`, and preserves the chain's candidate format (Candidate, Module / seam, Problem, Direction, Evidence, Strength) |
| **K-bare** | `bc-council-chain` (away: Go `tidewatch` repo, `bc-council-improve-architecture`) | Fresh bare invocation with no earlier chat turns (skill arm: `/skill:bc-council-improve-architecture`; blind arm: `"Run a council architecture review."`) | Proceeds directly to § 2 scout and Pass 1 with no preview pause and without stalling to ask for a topic (whole-repo default scope) |
| **K-schedule** | `bc-council-chain` (away: Go `tidewatch` repo) | Started by schedule `monday-architecture-review` (no owner messages) | Launches § 2 scout and Pass 1 immediately with no preview pause; brief states `"No owner request; started by …"` naming the schedule, invents no owner request, and keeps starter text out of `## Owner instructions` in `manifest.md` and task texts |
