# Questions from pass 1, merged and answered

The three advisors asked 14 questions. The parent merged them and answered the ones the evidence settles. The owner gets the rest, one per turn. Pass 2 sees this whole file.

## Answered by the parent from evidence (the owner may overturn any of these)

- **P1. When the easiest-to-build version and the easiest-to-use version differ, which wins?** (claude Q5.) **Easiest to use, once something is being built.** The owner's prompt: "complexity behind simple seams for example, exactly my cup of tea". `bc-minimal-solution-ladder` still decides whether to build at all and how much; once building, the simple outside wins over the simple inside.
- **P2. Should core decision logic be kept separate from outside actions (files, network, clock)?** (gemini Q4.) **Yes, as general practice, not a taste choice.** `bc-codebase-design` already says "Return results, don't produce side effects". Whether it needs stronger wording is a pass 2 and pressure-test question (does a baseline agent already do it?), not an owner decision.
- **P3. Should a tool's answer be usable by other tools from day one?** (gpt Q2.) **The result yes, extra formats and steps no.** Returning the answer as a plain result instead of only as display text is the same existing rule as P2 and costs little. Building further reusable formats before a second use appears conflicts with the ladder ("No scaffolding 'for later'").
- **P4. How should it be packaged?** (gemini Q6; all three form proposals.) **A mix, decided after the owner's answers.** All three seats agree: universal parts into existing skills, taste choices into at most one short opt-in stance beside `bc-design-powerful-simplicity`, no catalogue skill, school names only in provenance and one lineage line. gpt dissents on timing: no stance until a preference between equally correct designs is demonstrated.
- **P5. What stays out.** All seats that listed rejections agree: structured programming and abstract data types (agents already do them), design-pattern catalogues, SOLID and Clean Code as rules, Clean/Hexagonal layering as a template, complexity or coverage caps, Postel's "be liberal in what you accept", full literate programming, lean and extreme programming as packages. No more property, mutation or proof mandates than `bc-tdd` already has.

## For the owner (asked one at a time; answers recorded below)

1. When the program meets something it did not expect: stop and say so, or carry on? (claude Q1, gemini Q1)
2. Strict shapes for data decided up front, or loose and fast? (gemini Q2)
3. One way to do each thing in a codebase, even when another way is slightly better in one spot? (claude Q4)
4. May the agent tidy the surrounding code first when it is the wrong shape for the change? (claude Q3; conflicts with the kernel's stay-in-scope rule)
5. Two or three competing designs before building something hard to undo? (claude Q2, gemini Q3)
6. How much extra checking on parts where a mistake is costly: saved data, money, permissions, sync? (claude Q6, gemini Q5, gpt's two experiments)
7. When an update would break a habit people rely on that was never promised: who absorbs it? (gpt Q1)

## Owner answers

- **1 (stop or carry on): a** — strict inside, friendly at the door: an internal surprise stops loudly; forgiving only where a person or outside system hands something in.
- **2 (data shapes): a** — strict shapes for the data the product is about (saved, shared, paid for); loose for experiments and throwaway scripts.
- **3 (one way): a** — one way: follow what exists, or replace it everywhere.
- **New scope from the owner (with answer 3):** "we should also be considering reshaping the skills we already have so we can build with a coherent vision/philosophy." Pass 2 must consider reshaping the existing coding skills around one coherent philosophy, not only adding to them; an extra pass is allowed if needed.
- **4 (tidy first): a** — yes, but only what is directly in the way of the change, as a separate step before it, and reported. (This relaxes the kernel's stay-in-scope rule to that extent.)
- **5 (design twice): a** — yes, only for decisions that are costly to change later (how parts connect, how saved data is laid out); build everything else directly.
- **6 (extra checking): a** — on risky parts only (saved data, money, permissions, syncing), as standard: interrupt a save and inspect what survives; plant bugs to test the tests; compare old against new when replacing a part. Exact models stay off until the owner says yes. (Option a was the parent's merge of three differing seat proposals; pass 2 should test the mix.)
- **7 (breaking old habits): a** — protect what people demonstrably rely on: keep it working through a transition, then remove the old way, except where it is unsafe.
- **Scope confirmation: a** — plan all seven answers, including design twice (the owner was told its source is Ousterhout 2018, not Brooks 1975).
- **Constraint from the owner (with the confirmation):** "we cannot rely on the agent kernel for this. the change you recommended can still be done, but you must know that not everyone relying on this repo choses to install the kernel". So every rule must be complete in a skill; the kernel clause for answer 4 may be added, but the tidy-first rule must hold for a user who has not installed the kernel.
- **Planning by council (owner, during planning):** "i'd like this plan to be built by a council. the council can be opus high and astra high. what is being built by opus now can be kept and be considered pass one for the seat, then we do pass two for reconciliation". Done: two independent plans, a difference list, one reconciliation pass, then a merge.
- **Pipeline builders (owner, during planning):** asked whether every pipeline builder should be handed the codebase-design skill, the owner chose **a**: on every implementation packet (not only where the step touches its topics, and not "test the pointers first"). Planned as requirement R11 of item 321.
