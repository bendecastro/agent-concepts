# 37signals: Epicenter Design

## 1. In one paragraph

37signals, the company behind Basecamp, HEY and Fizzy, described Epicenter Design in its 2006 book *Getting Real*. The company was explaining how it built web applications with small teams, limited time and a willingness to leave good ideas out. Its designers noticed that people often designed the frame of an application first — the navigation, sidebar, logo and other furniture — then squeezed the actual work into whatever space remained. They proposed reversing that order. Start with the one thing without which the screen would have no reason to exist. Design that properly. Then add the next most important thing, and continue outward. The result might be spacious or dense. **The distinctive idea is the order in which you make decisions, not a particular look.** [Epicenter Design](https://basecamp.com/gettingreal/09.2-epicenter-design) · [37signals on the book’s origins](https://37signals.com/podcast/built-on-intuition/) · [The authors’ caveats](https://basecamp.com/gettingreal/01.3-caveats-disclaimers-and-other-preemptive-strikes)

## 2. Its ideas

### Start with what the screen cannot live without

> Whatever the page absolutely can’t live without is the epicenter.

Imagine designing a page for reading a blog post. Start with the post itself. Work out how the title, paragraphs, illustrations and links should read together. Only then consider comments, categories and navigation. The important part gets to establish the shape of the page, rather than inheriting it.

**Fizzy — an open card.** The card gets a large title, a readable body and tools alongside it. The conversation follows the card. The underlying [page template](https://github.com/basecamp/fizzy/blob/main/app/views/cards/show.html.erb) even renders the card before its messages. Compare the [board](https://www.fizzy.do/assets/images/board.webp) with the [card illustration](https://www.fizzy.do/assets/images/features-01.webp).

This is my reading of the product, not evidence that its designers explicitly followed the book when building it.

[Source: Epicenter Design](https://basecamp.com/gettingreal/09.2-epicenter-design)

### Design the experience before committing to the machinery

> The interface is your product.

Sketch what the person will see and do before committing to an expensive implementation. A wrong idea is easier to abandon when it is still a sketch. Importantly, the book advocates revising that interface throughout development, not producing an untouchable specification.

**Basecamp — the Schedule calendar.** In the later book *Shape Up*, Ryan Singer describes figuring out a modest calendar by sketching a two-month grid with dots on event days and a list underneath. Selecting a day takes you to its events. The sketch settled what the calendar was for without specifying every visual detail.

[Interface First](https://basecamp.com/gettingreal/09.1-interface-first) · [The Dot Grid, including sketches and finished design](https://basecamp.com/shapeup/1.1-chapter-02)

### Build less, rather than merely showing less

> Build half a product, not a half-ass product.

This is more radical than hiding advanced features behind a menu. Ask whether the feature should exist at all. Give the smaller promise a complete, satisfying implementation.

**Basecamp — Messages.** The original team started with messages, postponing milestones and to-do lists. That let actual use inform what came next. Years later, the Dot Grid deliberately omitted dragging events between dates and drawing multi-day events across the calendar. Those capabilities weren't hidden. They weren't part of the solution.

[Half, Not Half-Assed](https://basecamp.com/gettingreal/05.1-half-not-half-assed) · [Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02)

### Let the current job outweigh visual uniformity

> It’s better to be right than to be consistent.

The same information may deserve different presentations at different moments. A calendar might be a grid when choosing a date and a list when reading the day's commitments. A global search box doesn't automatically deserve space everywhere.

**HEY — Focus & Reply.** When reading incoming mail, new arrivals matter. When sitting down to answer accumulated correspondence, those same arrivals are interruptions. HEY gives you a separate experience containing just the messages marked Reply Later. You can answer several without returning to the inbox, and leave the rest for another session.

Notice how much stronger that is than enlarging the reply editor. The surrounding application changes to support a different intention.

[Context Over Consistency](https://basecamp.com/gettingreal/09.6-context-over-consistency) · [HEY’s Focus & Reply](https://help.hey.com/article/764-focus-and-reply)

### Make the small decisions yourself

> Decide the little details so your customers don’t have to.

A settings screen can be a collection of decisions the designer declined to make. Every preference also creates another combination to implement, explain and test.

**Basecamp — the original Messages and Overview screens.** The team chose 25 messages per page, newest first, and five recent projects on the dashboard. Customers didn't have to configure those numbers. These are historical examples, not current product specifications.

The principle isn't that preferences are inherently bad. It's that there should be a reason to burden the user with a choice.

[Avoid Preferences](https://basecamp.com/gettingreal/06.4-avoid-preferences)

### Design the first visit as seriously as the hundredth

> Design for regular, blank, and error states.

The book points out that developers spend most of their time looking at applications full of test data. New customers encounter the opposite. An empty screen needs to answer three questions: What is this? What can I do now? What will it look like when I'm using it?

**Fizzy — the Playground board.** In Ben's supplied study, an instructional card called “Next, make two more columns” lives on an actual board. The lesson uses the same object someone will later use for their own work. The product itself becomes the demonstration.

[Three State Solution](https://basecamp.com/gettingreal/09.3-three-state-solution) · [The Blank Slate](https://basecamp.com/gettingreal/09.4-the-blank-slate) · [Fizzy product tour](https://www.fizzy.do/)

### Treat recovery as part of the work

When something goes wrong, the person's immediate purpose changes. They may no longer be trying to send a message; they're trying to stop the wrong message going out.

**HEY — the sent-message confirmation.** For a few seconds after sending, the confirmation offers Undo. Clicking it or pressing Q reopens the message as a draft. The confirmation is useful precisely when the user might need to act on it.

[Get Defensive](https://basecamp.com/gettingreal/09.5-get-defensive) · [HEY’s Undo Sending, with screenshot](https://help.hey.com/article/820-how-do-i-undo-sending-a-message)

### Design with actual words

Placeholder text turns meaningful information into decorative grey shapes. Real titles reveal awkward wrapping, similar names expose ambiguity, and realistic forms reveal what the application is actually asking people to do.

**Fizzy — board cards.** Try the [board layout](https://www.fizzy.do/assets/images/board.webp) with three similarly named maintenance jobs for different buildings. Can someone distinguish them before opening each card? That's a more revealing test than filling the board with perfectly varied, short titles.

This particular test is my application of the book's advice.

[Use Real Words](https://basecamp.com/gettingreal/11.4-use-real-words)

## 3. What it looks like across surfaces

The original advice concerns web applications. These are my translations of [Epicenter Design](https://basecamp.com/gettingreal/09.2-epicenter-design) and [Context Over Consistency](https://basecamp.com/gettingreal/09.6-context-over-consistency), not additional rules published by 37signals.

| Surface | What I would do |
|---|---|
| Desktop | Design the document, photograph or conversation at a useful size first. Decide what deserves the remaining width afterwards. |
| Phone | Establish the smallest complete interaction. For a calendar, that might be finding a day and reading its events, rather than shrinking an entire desktop calendar. |
| Terminal / CLI | Write the useful answer first. Design the default output around it, then decide which supporting details deserve flags. If the command fails, make the cause and recovery the answer. |
| Voice | Speak the answer or necessary question first. Offer details afterwards. Don't make someone listen through a menu of unrelated capabilities. |
| Dense all-day tool | If the work is comparing 40 orders, the aligned rows and meaningful differences are the epicenter. Protect their density from oversized cards, decorative headers and unnecessary navigation. |

The authors explicitly caution against applying their whole development philosophy indiscriminately to life-critical or financially critical systems. They also say they aren't claiming to have invented all these techniques. [Their own limits](https://basecamp.com/gettingreal/01.3-caveats-disclaimers-and-other-preemptive-strikes)

## 4. Where it goes wrong

**A clean screen can conceal the way forward.** Nielsen Norman Group's testing found that people discovered less content and took longer when websites hid their main navigation. That study concerns navigation, not every concealed control, but it directly challenges the assumption that removing visible options necessarily makes a product easier. [Study and methodology](https://www.nngroup.com/articles/hamburger-menus/)

**Context can become an excuse for unpredictability.** Changing a calendar from a grid to a list can help. Changing what the same icon means between those views makes people relearn the application. Jakob Nielsen's consistency principle offers a useful counterweight: people shouldn't have to wonder whether different words or actions mean the same thing. [Usability heuristics, particularly numbers 4 and 6](https://www.nngroup.com/articles/ten-usability-heuristics/)

**The designer can choose the wrong center.** A beautiful writing surface is a poor replacement for a comparison tool if the person's real job is reconciling versions. The later *Shape Up* account of the calendar is instructive: the team researched which part of the broad request mattered before narrowing its solution. [Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02)

**A smaller product can simply be inadequate.** Someone whose job requires rescheduling events by dragging them will not be satisfied by the Dot Grid. That's a deliberate trade-off, not something visual polish can repair. [The excluded capabilities](https://basecamp.com/shapeup/1.1-chapter-02)

## 5. Against the draft

**Already present:** Ben's draft has a remarkably close reading of this school. Its emphasis on intention, different compositions for scanning and working, selective density, controls on the objects they change, and teaching through use all fit. The supplied Fizzy study provides particularly good evidence for its distinction between deliberate empty space and wasted space.

**What the school adds:** The draft mostly describes how to judge the result. Epicenter Design also tells the agent **how to begin**. Temporarily remove the shell, design the indispensable unit, and put the rest back in order of importance. That is a practical intervention against an agent reflexively producing another dashboard template. [Epicenter Design](https://basecamp.com/gettingreal/09.2-epicenter-design)

The other substantial additions are questioning whether complexity needs to exist, declining unnecessary settings, using realistic content, and treating the first empty visit as a separate design problem. The general `bc-design` skill already covers empty and error states, consistency, accessibility and density. I would extend those checks rather than duplicate them.

**Where they differ:** Ben likes dressing complexity up behind simplicity. 37signals would first ask whether to throw some of that complexity away. Ben likes unapologetically large elements and generous margins. Epicenter Design doesn't prescribe either. And while Ben's draft respects existing conventions, the book is more willing to abandon repeated furniture when the current job makes it unnecessary.

My recommendation is to borrow the **order of design decisions** almost wholesale, but keep the stronger product-scope decisions and willingness to break conventions as explicit choices.

## 6. Candidates for Ben to pick

**E1 [stance]** Design the smallest complete piece of work first, without the application shell, then add surrounding elements in order of importance.

**E2 [stance]** Before hiding a piece of complexity, ask whether the product needs it at all, and propose removing it when the smaller promise would still be complete.

**E3 [everyone]** Test the design with realistic content, including long, repetitive and easily confused examples, before judging whether it works.

**E4 [stance]** Choose a good default for incidental decisions rather than adding a preference merely because several answers are defensible.

**E5 [stance]** Let a change of activity change the composition of the screen, even when that means dropping familiar furniture, while keeping the meaning of controls predictable.

**E6 [everyone]** On a first empty visit, show what the space is for, how to begin and what the person will gain by filling it.

**E7 [everyone]** When something goes wrong, make understanding and recovering from the failure the immediate focus of the interface.

**E8 [stance]** When a task repeats across several items, consider giving it a dedicated working view that excludes unrelated arrivals and preserves unfinished work.

**E9 [everyone]** Before concealing an action for visual simplicity, check whether someone who does not already know it exists can discover and use it.

## 7. Sources

### 37signals and *Getting Real*

- [The book](https://basecamp.com/gettingreal)
- [Built on Intuition — publication history](https://37signals.com/podcast/built-on-intuition/)
- [Caveats and limitations](https://basecamp.com/gettingreal/01.3-caveats-disclaimers-and-other-preemptive-strikes)
- [Half, Not Half-Assed](https://basecamp.com/gettingreal/05.1-half-not-half-assed)
- [Avoid Preferences](https://basecamp.com/gettingreal/06.4-avoid-preferences)
- [Interface First](https://basecamp.com/gettingreal/09.1-interface-first)
- [Epicenter Design](https://basecamp.com/gettingreal/09.2-epicenter-design)
- [Three State Solution](https://basecamp.com/gettingreal/09.3-three-state-solution)
- [The Blank Slate](https://basecamp.com/gettingreal/09.4-the-blank-slate)
- [Get Defensive](https://basecamp.com/gettingreal/09.5-get-defensive)
- [Context Over Consistency](https://basecamp.com/gettingreal/09.6-context-over-consistency)
- [Use Real Words](https://basecamp.com/gettingreal/11.4-use-real-words)

### Later products and independent evidence

- [Shape Up — Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02)
- [HEY — Focus & Reply](https://help.hey.com/article/764-focus-and-reply)
- [HEY — Undo Sending](https://help.hey.com/article/820-how-do-i-undo-sending-a-message)
- [Fizzy — official walkthrough and screenshots](https://www.fizzy.do/)
- [Fizzy — source code](https://github.com/basecamp/fizzy)
- [Nielsen Norman Group — hidden navigation study](https://www.nngroup.com/articles/hamburger-menus/)
- [Jakob Nielsen — usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)

Also consulted the supplied *Room to Work* study, Ben's draft and the general `bc-design` skill. These are local materials, not public web sources.