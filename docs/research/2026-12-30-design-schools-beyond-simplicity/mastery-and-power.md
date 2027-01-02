# Mastery and power: how people reach the deeper layers

## In one paragraph

Powerful simplicity promises "power in layers". The research says many people never reach the lower layers on their own, even after years of use. They are busy, what they know works well enough, and they rarely complain about a feature they have never heard of. Hiding can make everyday work faster while lowering awareness of what else exists. The philosophy can keep its calm but needs one addition: **hide the control if you must, but never hide the fact that it exists, and check that people know.** Three traditions contribute: research on becoming an expert, direct manipulation with its search descendants, and Jef Raskin's humane interface. Malleable software adds little here.

## The two questions, answered

### How does someone discover power that is hidden by default?

Often they don't, unless something on their normal path shows it.

- **Experience alone is not enough.** In a survey of 251 experienced Word users, "most experienced users rarely used the efficient keyboard shortcuts, favoring the use of icon toolbars instead" ([Lane et al. 2005](https://www.ruf.rice.edu/~lane/papers/hidden_costs.pdf)).
- **Labels beside the slow route are weak.** "Users commonly ignore the displayed hotkey label since once the menu is open they already have access to their desired command" ([Grossman et al. 2007](https://www.dgp.toronto.edu/~ravin/papers/chi2007_learninghotkeys.pdf)).
- **Other people help.** In a study of 51 users customizing software, "All users in this study borrowed some or all of their customization files from other people in the organization" ([Mackay 1991](https://perso.lisn.upsaclay.fr/mackay/pdffiles/CHI91.Triggers.pdf)). Someone using a tool alone lacks this route (my inference).
- **Repetition and irritation help.** In the same study, 43% cited "Notice own repeated patterns" as a trigger and 41% "When it gets too annoying". The top barrier was "Lack of time", at 63%.
- **Seeing it during the task helps most,** judging by the studies below (my reading).

### When does progressive disclosure fail?

1. **When the hidden thing is a main route.** Nielsen Norman Group tested 179 people on six websites. On desktop, "people used the hidden menus in only 27% of the cases, while they used visible or combo navigation almost twice as much: in 48% and 50% of the cases, respectively" ([NN/g 2016](https://www.nngroup.com/articles/hamburger-menus/)). On phones it was 57% hidden against 86% partly visible. This is a consultancy study of website navigation, not of advanced features in a daily tool. Partly visible did about as well as fully visible on desktop, which favours the owner's middle ground.
2. **When people are expected to grow.** Three lab studies found that "personalized interfaces tradeoff awareness of unused features for performance gains on core tasks" ([Findlater & McGrenere 2010](https://www.cs.ubc.ca/labs/edapt/papers/findlater2010.pdf)). In the first, hiding PowerPoint's advanced features sped up core work, but people later recognized fewer unused features.
3. **When the way in is unclear.** Even its advocate Jakob Nielsen says: "It must be obvious how users progress from the primary to the secondary disclosure levels" ([NN/g 2006](https://www.nngroup.com/articles/progressive-disclosure/)).

**The evidence is contradictory.** Nielsen reports that people who began with a limited word processor were later "52% faster" on advanced tasks than people who had everything from the start ([his summary](https://www.nngroup.com/articles/training-wheels-user-interface/); I did not open the original experiments). Findlater and McGrenere say later work using the approach in a graphical interface "yielded negative results (Bannert, 2000)", also unopened. Their own first study found lower recognition but no measurable slowdown on new tasks. Their third found the slowdown but no significant recognition difference, and it tested rearranged menus, not hidden features.

**My reading:** starting small is sound. Starting small *silently* is the risk.

## School 1: Research on becoming an expert

**The idea.** People do not climb from beginner to expert just because a ladder exists. A new method costs time now and pays later, so they stay with what works. Design has to make the better route visible and the first attempt cheap.

**Origin.** The root is John Carroll and Mary Beth Rosson's "paradox of the active user": "Their paramount goal is throughput", and "their skill tends to asymptote at relative mediocrity" ([paper](https://research.cs.vt.edu/ns/cs5724papers/4.mental.mental.carroll.paradox.pdf)). They call this a real tradeoff, not simply bad design. [Cockburn and colleagues](https://hal.science/hal-02874746/document) survey what followed. They separate switching to a faster method from learning that more functions exist. A shortcut hint helps only with the first.

**Examples.** Both are research prototypes.

- *ExposeHK.* Holding the modifier key shows every shortcut on top of its own button. It follows Gordon Kurtenbach's principle, quoted in the paper: "guidance should be a physical rehearsal of the way an expert would issue a command". In one study, 99% of selections used shortcuts, against 64% with audio feedback ([Malacria et al. 2013](https://hal.science/hal-01894253v1/document)).
- *Blur.* After a toolbar click, a small see-through notice briefly shows the typed alternative "without requiring or demanding attention" (Cockburn survey). That is close to the owner's idea of calm.

**Where it goes wrong.**

- ExposeHK was taught before it was tested: "all three studies included explicit instruction and practice". The authors admit nothing on screen helps people discover it. It solves learning, not finding.
- Quiet hints can fail quietly. The survey warns that a notice like Blur's "may go unnoticed, resulting in a missed opportunity for improvement".
- Force works in labs. Disabling menu selection was one of two techniques that raised shortcut use "by over 100%" (Grossman). It would be intolerable in a calm tool.

**What it adds.** Neither file separates "can they use it?" from "do they know it exists?". Ordinary think-aloud tests tend to miss the second: "It is more difficult to identify awareness and transition issues, since it is unlikely the user would verbalize these issues". In that ten-person AutoCAD study, sessions with a coach offering suggestions found 7.55 learning problems per task, against 2.8 ([Grossman, Fitzmaurice & Attar 2009](https://www.tovigrossman.com/papers/2009%20chi%20learnability.pdf)).

**Conflict, and who wins.** Teaching interrupts; the philosophy protects attention. Calm should win over tips, tours and pop-ups. Awareness should win over a perfectly bare screen when the tool is used daily and the hidden power changes what the person can do.

## School 2: Direct manipulation, and searching by touching

**The idea.** Keep the things people care about on screen and let them act on those things. Actions are quick, visible and reversible, so trying something is safe and exploring becomes a way to learn.

**Origin.** [Ben Shneiderman, 1983](https://www.cs.umd.edu/~ben/papers/Shneiderman1983Direct.pdf): "visibility of the object of interest; rapid, reversible, incremental actions". He had layers too: a "Layered or spiral approach to learning that permits usage with minimal knowledge". The difference is that the *objects* stay visible while knowledge deepens.

**Examples.**

- *Flamenco, a Berkeley image browser.* Clickable categories with result counts sat beside a search box. Thirty-two art history students used it without an introduction to its features. On two find-them-all tasks, 77% and 81% found every match, against 21% and 57% with plain search. "90% of the participants preferred the metadata approach overall", although it was slower. People said the opening page gave them "ideas about what to search for" ([Yee et al. 2003](https://flamenco.berkeley.edu/papers/flamenco-chi03.pdf)).
- *Gmail search chips.* After a search, a row of filters appears below the search box, so people can narrow results without typing search operators ([Google 2020](https://workspaceupdates.googleblog.com/2020/02/gmail-search-chips-ga.html)). This is a product announcement, not evidence that it worked.

**Where it goes wrong.** Shneiderman warned that an icon "may require as much or more learning time as a word", and that experienced users may prefer 50 document names to 10 icons. So "add icons" is not the whole answer for the bookmark rows. Edwin Hutchins, James Hollan and Donald Norman add that "a repetitive operation is probably best done via a script" ([paper](https://hci.ucsd.edu/hollan/direct-manip.pdf)). Flamenco also had rich metadata, and for a simple single-category search about half preferred plain search.

**What it adds.** The philosophy says to open choices from the object that invites them. This school goes further: *the facts already on screen can be the controls*. That adds power without adding objects.

**Conflict, and who wins.** Flamenco showed its categories from the start; the philosophy would hold them back. For a tool people mostly search by name, calm should win on the empty screen and filters should win once results appear. If people often arrive without knowing what they want, show the categories at the start.

## School 3: Raskin's humane interface

**The idea.** Good tools become habit. Habit needs the same action to do the same thing every time, so interfaces should avoid modes, avoid rearranging themselves and not split people into beginners and experts.

**Origin.** Jef Raskin, *The Humane Interface* (2000). I read three sections on an unofficial host. He is the sharpest critic of hiding: "If an interface forces you to memorize the fact that a feature exists, that feature is invisible" (visibility (unofficial copy, not linked)). He also rejects the ladder: "You independently know or do not know each feature" (beginner-expert myth (unofficial copy, not linked)).

**Examples.** Both are his. Windows 2000's adaptive menus rearranged themselves, and one user "found it upsetting". San Francisco's BART ticket machines needed large numbers and arrows to explain a confusing order of steps.

**Where it goes wrong.** Much of it is argument, not measurement. Evidence cuts against his blanket dislike of adaptation: in Findlater and McGrenere's third study, accurate adaptive menus were fastest for familiar items, though slowest for new ones. His preference for one way to do each thing conflicts with the keyboard and touch equivalents that `principles.md` rightly requires. And "make every feature of a product visible", taken literally, is the bloat the owner rejects.

**What it adds.** Someone may be expert in folders and new to filters on the same day. "Newcomer" describes a person's relation to a feature, not a kind of person.

**Conflict, and who wins.** Raskin should win on stability and on refusing beginner modes. The philosophy should win on how much is shown at once.

## An honest challenge to "remove before hiding"

The philosophy first asks whether the job is complete without a feature. A study of 53 Word users complicates that. Only 24.5% wanted just the functions they use, 45% preferred unused ones tucked away, and 51% said it was important to keep discovering new ones ([McGrenere & Moore 2000](https://www.cs.ubc.ca/~joanna/papers/GI2000_McGrenere_Bloat.pdf)). Unused does not always mean unwanted. The authors still recommend eliminating unused functions, so this refines the owner's rule and does not overturn it. The trap is circular: hide a feature, see that nobody uses it, then remove it for lack of use.

## Candidates

**M1. Hide the control, not its existence.** For every useful feature you hide, leave one quiet, named trace on the ordinary path. After someone has done normal work, check that they know the feature exists.
- *Check:* after a session, show a newcomer the hidden features mixed with a few invented ones and ask which the tool has. It fails if they miss one that would have helped, or cannot tell real from invented. An agent alone can only check that each feature has a trace visible without hovering, opening or searching.
- *Belongs in:* general checks, extending principles 1 and 12. Those ask whether people can find actions, not what they know after use.
- *Source:* Findlater & McGrenere 2010; Grossman et al. 2009. *Confidence:* experiment for the problem; my inference for the remedy.
- *Bookmark manager:* filters may stay out of the empty screen, but searching must reveal them.

**M2. Let the results offer the next step.** When a search returns a mixed or long list, offer the few filters that would narrow *these* results, with counts. Clear them with the search.
- *Check:* run a broad, a narrow and an empty search. It fails if a newcomer cannot narrow the broad one without help, if a filter leads to zero results, or if filters remain when there is nothing to narrow.
- *Belongs in:* stance.
- *Source:* Yee et al. 2003; Gmail as an example. *Confidence:* experiment for visible categories with counts; my inference for showing them only after a search.
- *Bookmark manager:* one line under the search box, such as "Folders 4 · Websites 31 · Images 12". In a terminal, print it after the results; by voice, offer one narrowing question.

**M3. Make visible facts usable.** Before adding a control, ask whether a fact already on screen could do the job. If it can, make it look usable.
- *Check:* for each fact in a row, say what a person might want from it. It fails if a common need requires retyping something already visible, or if a usable fact looks identical to plain text.
- *Belongs in:* stance.
- *Source:* Shneiderman 1983; Yee et al. 2003, whose participants liked category links on individual items. *Confidence:* established theory; my inference for this wording.
- *Bookmark manager:* location opens that folder and date shows what was saved around then. Give both a visible cue, on the selected row at least.

**M4. Let the beginner's route rehearse the expert's.** Show the faster way in the same place and with the same motion the expert will use, not as a note after the slow way is finished.
- *Check:* take the three commonest expert actions and compare the beginner's steps. It fails if learning the fast way means abandoning the slow one and starting again.
- *Belongs in:* stance, under "Power in layers".
- *Source:* Malacria et al. 2013. *Confidence:* experiment, though participants were taught the technique first.
- *Bookmark manager:* typing "image" in the search box offers "Only images" there. Beginners pick it and experts type it, in one box. A command-line tool can do the same through completion.

**M5. Teach at the moment of repetition.** Offer a better way when someone has just repeated the slow one several times. Say it once, quietly, beside the work, and stop if they ignore or dismiss it.
- *Check:* repeat a slow route five times, dismiss the offer, then repeat again. It fails if nothing appeared, if it blocked work, or if it returned.
- *Belongs in:* stance, under "Calm over time".
- *Source:* Mackay 1991; Carroll & Rosson. *Confidence:* my inference from interviews and theory. Quiet hints may go unnoticed, so never make this the only trace.
- *Bookmark manager:* after several scrolls through a long folder, offer "Search in this folder".

**M6. One tool, not a beginner's and an expert's.** Treat people as new to a feature, not new to the product. Do not add beginner modes or move controls as someone gains experience.
- *Check:* compare a first-day screen with a heavily used one holding the same content. It fails if a control changed place, name or meaning without the person choosing it.
- *Belongs in:* stance.
- *Source:* Raskin 2000; Findlater & McGrenere 2010. *Confidence:* practitioner view; experiments are mixed.
- *Bookmark manager:* do not show Browse as a button for a week and then fade it to text. Pick one form that works for both.

**M7. Low use of a hidden feature is not a reason to remove it.** Before proposing removal, say whether the feature is unwanted, rarely needed or simply unknown.
- *Check:* every removal proposal based on low use states whether people could see the feature while use was measured. It fails if that is missing.
- *Belongs in:* stance, under "Remove before hiding".
- *Source:* McGrenere & Moore 2000; NN/g 2016. *Confidence:* my inference from a survey and a usability study.
- *Bookmark manager:* test M2 before treating filters as unwanted.

## The most valuable one

**M1.** It addresses the place where "power in layers" can fail while the current checks pass: people complete their tasks, report no problem and never learn what they missed. It costs little visual space and applies to a screen, a terminal or a voice. M2 is its best concrete form for the bookmark manager.

## Looked at and rejected

- **Malleable software (Ink & Switch):** its "gentle slope" is about reshaping tools; it does not solve noticing the first step.
- **Instrumental interaction (Michel Beaudouin-Lafon):** useful for comparing tools, but adds no separate rule beyond School 2.
- **Bret Victor, *Magic Ink*:** treats interaction as a last resort for information software; says little about growing skill.
- **Douglas Engelbart and Alan Kay:** not studied; I opened no original source, so this is a gap, not a verdict.
- **Training-wheels interfaces:** contradictory evidence, and they need the modes M6 avoids.
- **Forced learning, such as disabling the slow route:** effective in the lab, but it overrides the person's choice.

## What remains uncertain

- No study I opened tested a calm daily tool over months. Most were lab sessions or surveys, published between 1983 and 2016.
- I found no experiment on filters that appear only after a search. Try M2 with real newcomers.
- I did not inspect the bookmark manager. Its details come from the brief.

## Sources

**Fetched** (text retrieved; relevant sections read, not every page)

- [Carroll & Rosson, Paradox of the Active User](https://research.cs.vt.edu/ns/cs5724papers/4.mental.mental.carroll.paradox.pdf)
- [Cockburn, Gutwin, Scarr & Malacria 2014](https://hal.science/hal-02874746/document)
- [Lane et al. 2005](https://www.ruf.rice.edu/~lane/papers/hidden_costs.pdf)
- [Grossman et al. 2007, hotkeys](https://www.dgp.toronto.edu/~ravin/papers/chi2007_learninghotkeys.pdf)
- [Grossman, Fitzmaurice & Attar 2009, learnability](https://www.tovigrossman.com/papers/2009%20chi%20learnability.pdf)
- [Malacria et al. 2013, ExposeHK](https://hal.science/hal-01894253v1/document)
- [Mackay 1991](https://perso.lisn.upsaclay.fr/mackay/pdffiles/CHI91.Triggers.pdf)
- [McGrenere & Moore 2000](https://www.cs.ubc.ca/~joanna/papers/GI2000_McGrenere_Bloat.pdf)
- [Findlater & McGrenere 2010](https://www.cs.ubc.ca/labs/edapt/papers/findlater2010.pdf)
- [Shneiderman 1983](https://www.cs.umd.edu/~ben/papers/Shneiderman1983Direct.pdf)
- [Hutchins, Hollan & Norman](https://hci.ucsd.edu/hollan/direct-manip.pdf)
- [Beaudouin-Lafon 2000](https://www.csc.kth.se/utbildning/kth/kurser/DH3339/formdi09/p446-beaudouin-lafon.pdf)
- [Yee et al. 2003, Flamenco](https://flamenco.berkeley.edu/papers/flamenco-chi03.pdf)
- [Gmail search chips 2020](https://workspaceupdates.googleblog.com/2020/02/gmail-search-chips-ga.html)
- Raskin 2000, unofficial host: visibility (unofficial copy, not linked), monotony (unofficial copy, not linked), beginner-expert myth (unofficial copy, not linked)
- NN/g: [hidden navigation](https://www.nngroup.com/articles/hamburger-menus/), [progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/), [training wheels summary](https://www.nngroup.com/articles/training-wheels-user-interface/)
- [Malleable Software](https://www.inkandswitch.com/essay/malleable-software/), [Magic Ink](https://worrydream.com/MagicInk/)

**Not fetched** (claims about these are second-hand)

- The original training-wheels experiments by Carroll and colleagues
- Bannert 2000, cited by Findlater & McGrenere
- Kurtenbach's principle, quoted through Malacria et al.
- Scarr et al. 2011, Blur; the fetch failed, so it is described through the Cockburn survey
- Engelbart and Kay
