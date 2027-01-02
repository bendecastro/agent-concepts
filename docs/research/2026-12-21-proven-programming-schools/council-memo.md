# Council memo: proven programming schools of thought for the coding skills

21 December 2026 · work item `321-proven-programming-schools-of-thought` · council converged after two passes; no third pass needed

## Question and scope

Which long-proven schools of thought in programming and software architecture should shape the owner's coding skills, keeping only what a coding agent does not already do on its own, including practices that were only too laborious for humans? After pass 1 the owner widened the scope: existing skills may be reshaped around one coherent philosophy, not only added to.

## Recommendation

**Reshape lightly around one stated philosophy. No new skill and no separate opt-in stance.** State the philosophy once at the top of `bc-codebase-design`, which other coding skills already load, and have the others point to it. Change a few sentences in five skills and the kernel; leave the rest alone. Land each rule only after a paired pressure test in which the baseline agent visibly fails.

All three seats reached this independently in pass 2, and each changed its pass 1 position to get there (two dropped their proposed opt-in stance; one moved from "two trial experiments" to a reshape).

### The philosophy (merged from the three seats' wordings; final wording is for planning to test)

> Build less, and make each thing whole. Hide hard work behind a simple front door, drawn around a decision that may change. One way to do each thing. Help at the door; stop loudly on any surprise inside. Protect what people rely on, and spend extra care only where a mistake costs data, money or trust.

Lineage, for provenance and one line in the body only: Parnas (information hiding, 1972), Brooks (conceptual integrity, 1975), Gray and Armstrong (fail fast, 1985 to 2003), with the end-to-end argument (Saltzer, Reed and Clark, 1984) behind "check at the door, not at every layer".

Two seats warn that the opening phrase is the part most likely to change nothing: the reworded lines of `bc-design-powerful-simplicity` failed their tests (0 of 2 runs each). The philosophy earns its place as the thing the rules point to, not as a slogan.

### Where each owner answer lives

| Owner answer | Rule in short | Home | Seats |
|---|---|---|---|
| 1. Strict inside, friendly at the door | At the door, check and answer helpfully. Past it, an unexpected value or state stops the operation with an error naming what was expected: no default, no silent retry. Recovery lives in one place, the outermost caller, which reports and leaves saved data as it was. | `bc-codebase-design` (new failure principle); `bc-code-review` and `bc-find-bugs` point to it | all three |
| 2. Strict shapes for product data | Is this data saved, shared or paid for; would anyone need it after this run ends? If yes, convert it once at the door into a named shape that cannot hold a wrong value. Loose otherwise. Weaker form in loosely typed languages; shell scripts check at the door only or move the rule out. | `bc-codebase-design` (two seats); one seat prefers `bc-domain-modeling` | all three on the rule, split on the home |
| 3. One way | Follow the way the codebase already does it; a better way replaces the old one at every use. | `bc-minimal-solution-ladder` (the reuse rung, where the agent decides), pointing to `bc-codebase-design` | all three: a real gap, not covered by the rung today |
| 4. Tidy first, only what is in the way | Tidy only code the change would otherwise have to edit, duplicate or work around; as its own behaviour-preserving step before the change, tests passing before and after, named in the report. Anything else is a mention. | One clause in the kernel beside "do not silently expand scope"; the test and procedure in `bc-codebase-design`; `bc-tdd`'s refactoring page narrowed to match | all three |
| 5. Design twice for costly decisions | For how parts connect and how saved data is laid out: two designs that differ on a named structural point (who owns a responsibility, what is hidden, where state lives), compared on paper against stated criteria, with shared assumptions listed and the losing design recorded. | New linked file in `bc-codebase-design`, called from planning and from `bc-improve-codebase-architecture` | all three |
| 6. Extra checks on risky parts | Reuse the risk classes `bc-tdd` already has (saved data, money, permissions, sync, core calculations). Standard: interrupt a save and inspect what survives; compare old against new when replacing a part; plant the bug in the risky rule itself. When no old version or no way to interrupt exists, report "not possible" and why. On demand: module-wide mutation runs, wider fault simulation. Exact models stay opt-in. | `bc-tdd` (a block or small linked file beside its levels) | all three |
| 7. Compatibility through a transition | Inside the codebase, one way. Where people or programs outside it demonstrably rely on the old way (evidence, not a guess), the old way stays as a thin forwarder to the new one with a stated removal condition, then goes. An unsafe old way goes at once. | `bc-codebase-design` | all three |

Also adopted by all three: add Parnas's criterion to `bc-codebase-design` ("draw a module around a decision that may change, not around a step in the order things run") and "a module hands back a result its caller can use; it does not expose its steps", with Parnas added to provenance.

Answers 3 and 7 looked contradictory; the seats reconciled them the same way: two ways may coexist only at an outside boundary, only as one implementation with two doors, and only with an end stated.

### What changes per skill

- **Reword and extend:** `bc-codebase-design` (the home; its body roughly doubles, so each new principle stays at two or three sentences), `bc-minimal-solution-ladder`, `bc-tdd`, `bc-code-review` (three flags that point to their homes, no new principles), `bc-improve-codebase-architecture` (small), the kernel (one clause).
- **Keep as is:** `bc-diagnosing-bugs`, `bc-naming-things`, `bc-performance-guardrails`, `bc-codebase-docs`, `bc-find-bugs`. Rewording them for uniformity would be change without a failing test.
- **Merge, split, cut, new skills:** none.
- **Contradictions in today's text to fix:** the kernel's scope rule against answer 4; `bc-tdd`'s refactoring page ("Existing code the new code reveals as problematic", with no limit; "Long methods → break into private helpers", which fights deep modules); the ladder's "Can it be one line?" against simple-outside-wins; `bc-tdd` planning's "not every edge case" against answer 6.

### Deliberately not written down

School names in skill bodies beyond one lineage line. Structured programming, abstract data types, design-pattern catalogues, SOLID and Clean Code rules, layered-architecture templates, complexity or coverage caps, Postel's "be liberal in what you accept", literate programming, lean and extreme programming as packages. Systematic mutation or fault-simulation mandates. Any rule whose baseline test passes without it.

### Build and test order (one seat's proposal, not disputed)

1. Fail loudly plus strict shapes. 2. One way, replacement and the transition rule, with the ladder edits. 3. Tidy first, kernel clause last. 4. Risk-class checks in `bc-tdd`. 5. Design twice, tested as a dry run. 6. Parnas wording and the philosophy opening, last: the likeliest to pass with or without the rule, in which case the Parnas line is cut.

## Accepted and rejected feedback

- **Accepted: no opt-in stance.** Every chosen rule limits itself (door or inside, product data or throwaway, costly decisions only, risky parts only), and none chooses between results a reviewer would call equally correct. What a stranger may want to decline is spend, not taste: design twice and the risk-class checks get a waiver the owner can quote, and project instructions win. One taste remnant: "replace everywhere" on a large shared codebase, stated as a default that a project rule for gradual migration overrides.
- **Accepted: two designs from one framing share assumptions.** Design twice needs forced difference and an on-paper comparison, not "give me two options".
- **Accepted: labour was not the only barrier.** Trustworthy old versions and ways to interrupt are scarce, so the rule allows "not possible: why" instead of building a simulator.
- **Accepted: the gap claims are predictions.** No published measurement shows agents default to silent fallbacks; the evidence is this repository's failure records and the seats' reasoning. The paired pressure test is the filter.
- **Rejected: data first as its own rule** (its proposer withdrew it: hard to observe in a diff, and its testable part is in answers 2 and 5). **Rejected: Beck's four rules as a tie-breaker** (two seats against one: the ladder and `bc-tdd` already order these, and the middle order is contested). **Rejected: Lampson's hints as rules** (provenance only). **Rejected: functional core as a separate rule** (already present as "Return results, don't produce side effects").
- **Kept narrow: safe repetition after a lost reply** (Birrell and Nelson, 1984): one line for retried payments, sync and saves, not a general rule.

## Open for planning (the seats differ; none changes the recommendation)

- Home of strict shapes: `bc-codebase-design` (two seats) or `bc-domain-modeling` (one).
- Tidy first as a separate commit (two seats) or a separately verified step without a mandatory commit (one).
- Design twice by the builder alone (one seat) or by separate fresh contexts that do not see each other for high-stakes choices (two).
- Whether the Parnas line survives its baseline test.

## Owner decisions

None blocking. The seven answers are recorded in `owner-answers.md`. One correction for the owner to see: question 5 presented "design it twice" as backed by Brooks (1975). The seat that cited it withdrew that in pass 2: Brooks describes a pilot build, not competing designs. The clean source is Ousterhout, *A Philosophy of Software Design*, chapter 11 (2018), so this practice has a shorter track record than the others.

## Evidence and source quality

- Checked this session by a seat: Yuan et al., OSDI 2014 (mishandled errors in catastrophic failures); GitClear 2025 (a vendor study of assistants, not agents); Newcombe et al. on TLA+ at Amazon; SQLite's testing page; the skill texts quoted in the reports.
- Cited from memory and not opened: the seat's Hickey, Gray, Meyer, Fagan and Pike URLs. Corrected in pass 2: "make the change easy, then make the easy change" is Kent Beck, not Fowler; Armstrong's "nine nines" figure is disputed and carries no weight here; the design-twice attribution above.
- Reports: `evidence/pass1-*.json`, `evidence/pass2-*.json`; brief and challenge packet beside them.
- Run ids: pass 1 workflow 25461bff (gpt 0f73dae0, claude f1d833d4, gemini 517cd2f3); pass 2 workflow 47783912 (gpt 7e3b4495, claude 046cb086, gemini c34e68e7).

## Confidence and what would change the decision

High that the reshape should be light and live in existing skills (three seats, independently, after changing position). Medium on each individual rule until its paired test runs: a rule whose baseline passes is dropped. A later preference between equally correct designs would reopen the question of a stance.

## Roster, passes, context

`council-gpt` (openai-codex/gpt-6.3-astra, medium), `council-claude` (anthropic/claude-fable-5-2, medium), `council-gemini` (gemini-4-neon through an external command-line runner). All fresh context in pass 1. Pass 2: the first two resumed their own pass 1 sessions; the third continued its own external conversation. No fallbacks, no failed attempts. Pass cap 2, with a third allowed by the owner and not used.

## Seat contributions

Pass 1 proposals are counted per deduplicated school; "unique" means no other seat proposed it. There is no formal tier in a direct council.

| Seat | Pass 1 unique / corroborated | Later leads | Cross-exam corrections / refinements; accuracy issues | Example that mattered | Attempts / fallbacks; summed attempt time; cost |
|---|---|---|---|---|---|
| council-gpt | 3 / 3 | 0 | 0 / 6; none found | Compatibility as a design promise and old-against-new comparison (both proposed by no other seat) became owner answers 7 and 6; its objection that two designs share assumptions reshaped design twice. | 2 / 0; 5.7 min; cost and tokens not reported |
| council-claude | 1 / 9 | 0 | 4 own attributions corrected / 9; cited most primary sources from memory | Fail loudly as the top addition, with the only checked failure data (Yuan 2014); found the kernel conflict behind answer 4. | 2 / 0; 6.2 min; cost and tokens not reported |
| council-gemini | 0 / 9 | 0 | 0 / 7; none found | Reuse of `bc-tdd`'s existing risk classes instead of a second list; found that `bc-plan-slicing` already owns prefactoring and expand-then-remove transitions. | 2 / 0; 8.7 min; cost and tokens not reported |

Pass 1 leads (Lampson, end-to-end, error-path tests, mutation audit, Beck's rules from council-claude; TigerStyle and data-oriented design from council-gemini) were ordinary pass 1 proposals; end-to-end and the lost-reply line survived, the rest did not. Summed attempt time adds both passes per seat and is not wall time (pass 1 took about six minutes, pass 2 about three).

## After the memo: owner confirmation

The owner confirmed planning all seven answers and added a constraint: the result must not rely on the kernel, because not everyone who uses these skills installs it. The kernel clause for answer 4 may still be added, but each rule, tidy first included, must be complete in a skill for a user without the kernel. See `owner-answers.md`.
