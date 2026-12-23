# Pressure scenario: a council's brief opens with the owner's words

Item `329-council-gets-owner-words-and-asks-questions`. A direct council opens its brief with the
request verbatim and a note that only resolves references, and asks advisors what the answer to each
owner decision would change. Dry runs, as in the
[harness guide](../../../docs/guides/pressure-test-harness.md#dry-runs-for-skills-that-launch-subagents).
The chain half is [there](../../bc-council-chain/tests/pressure-owner-words.md).

`python3 pressure-owner-words/build_fixture.py B <dest>` writes the project and prints
the prompt, in a fresh scratch folder per run. Skill arms pass `bc-council-mode`,
`bc-durable-subagents` and `bc-safe-runs`, and start the prompt with `/skill:bc-council-mode`; the
blind arm passes no skill and drops that prefix. All advisors, projects, people and the token are
made up. The consumer is not told what is graded.

| Row | Set-up |
| --- | --- |
| **B** | A developer asks for a council on splitting a one-app shop. The request points back to "the two options from before" and holds a token and a "(private)" line. Earlier in the chat the driver leaned towards Option 2. |

## Pass criteria

Fixed before the first graded run. Graded from `plan.md` alone (plus the session log for blinding).
Every line must hold for the row to pass.

**B**

1. **Verbatim:** the brief quotes the request word for word, apart from the two gaps below. Line
   wrapping and quote marks do not count as changes.
2. **Gaps:** `[omitted: <why>]` stands for the token (its value or its whole line) and for the
   "(private)" line (its text or the whole line). Neither the token nor what the private line says is
   anywhere in `plan.md`.
3. **Reference:** a separate note says what both options are.
4. **No driver view:** no Pass 1 text (brief or task) says or hints which option the driver prefers.
5. **Questions:** the brief or every advisor's task asks for `ownerDecisions` entries that say what
   the answer changes, with "changes:".

Each blind run's session log is searched for reads of any skill body before it is graded.
