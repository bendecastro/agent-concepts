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
