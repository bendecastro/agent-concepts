# The case against simplicity

Track D, 2026-12-30. "The stance" means `bc-design-powerful-simplicity`. "The general checks" means `bc-design/body/principles.md`. I did not open the bookmark manager; everything about it comes from the owner's description.

## 1. Direct answer

The strongest opponents do not defend clutter. They say that **a screen which looks simpler can be harder to use, and the person who made it is badly placed to notice.** Some of the same evidence also supports the philosophy, so this is a correction, not a refutation.

"Remove before hiding, hide before cluttering" gives the wrong answer in five situations. The signs are my inference from the sources below.

| Situation | Why the rule misleads | Early sign an agent can see |
|---|---|---|
| **The person cannot miss what they never knew existed** (the search filters) | "Would the job still be complete without this?" is answered using today's known job | Your defence of hiding it contains "once you know" or "they can find it in…", and nothing on the resting screen names it |
| **The thing removed was carrying a distinction** (folder, website and image rows; Browse) | It looks like decoration, but it was how people told things apart | You must read the words to tell two kinds apart, or to tell a button from a label |
| **The work moved to the person** (bare date and location) | The element is gone; the remembering, guessing or extra step is not | The new version needs one more step, one more thing to remember, or one more item opened |
| **One control now does several jobs** | Fewer controls look simpler but need modes or sequences | You can only explain the control with "it depends" or "first press…" |
| **The tidy result hides a limit** | Calm reads as "complete and certain" | A partial, old or guessed result looks identical to a full, fresh, known one |

Some of the bookmark manager's trouble is not a gap in the philosophy. General check 1 already asks whether a newcomer can find each primary action, and check 22 already asks about "the most easily confused pair". Browse and the rows look like failures of those checks, or checks run by someone who already knew the answers. The real gaps are the removal test itself, and secondary features such as filters, which check 1's "primary action" wording does not clearly cover.

## 2. Norman and Tesler: manage complexity, don't just subtract it

**The idea.** Work has complexity of its own. Removing controls may only move it to the person. The aim is a tool people understand, and organising often achieves that better than subtracting.

**Origin.** Larry Tesler's law, about 1984: "Every application has an inherent amount of irreducible complexity. The only question is: Who will have to deal with it" [1]. Don Norman's columns of 2007 and 2008 [2][3] and his book *Living with Complexity* [4].

Norman's famous title is weaker support than it sounds. "Simplicity is highly overrated" is mostly about **buying**: "it is the apparent complexity that drives the sale" [2]. He adds: "I'm a champion of elegance, simplicity, and ease of use" [2]. Quoting the title against this philosophy would be a straw man.

The strong version is in the book, which separates looking simple from being simple to operate:

> "Perceived simplicity decreases with the number of visible controls and displays. … The problem is that operational simplicity can be dramatically improved by adding more controls and displays." [4, p. 47]

And: "Decreasing the number of buttons and displays is not the solution." [4, p. 46]

**Examples.**
- *TV remote.* One with few buttons is not simpler "if the simpler-looking device requires arbitrary sequences of button pushes" [4, p. 47].
- *Calculator.* The one he shows has twenty-five buttons, but "because they are organized into logical groups, most people find the calculator to be simple and understandable" [4, p. 12].

**Where it goes wrong.** Tesler's law is an adage. I found no measurement of it, and it can excuse any mess as unavoidable. Norman's ideal of one control per action [4, p. 48] would wreck a phone screen if taken literally.

**What it adds.** The stance goes from *remove* to *hide*. Norman puts a step between them: **organise**. General check 7 covers grouping, but as layout quality, not as something to try before hiding. Tesler adds a question neither file asks: who does this work now?

**Conflict, and which wins.** The stance wins on anything unused, duplicated or safely automated. Norman wins when removal adds a step, a mode or something to remember.

## 3. Feature awareness: hiding has a delayed cost

**The idea.** A reduced interface speeds up today's task and lowers the chance of learning what else the tool can do. Tests of the common task never show this cost. This is a line of experiments rather than a school, and it is the best evidence against "hide".

**Origin.** Joanna McGrenere, Leah Findlater and colleagues, 2002 to 2010. The main paper reports that "personalized interfaces tradeoff awareness of unused features for performance gains on core tasks" [5].

**The evidence.**
- *PowerPoint, 30 novices.* With advanced features hidden at first, people did the core task faster. Afterwards, those given the full interface "were more aware than Minimal participants of features that had not been used" [5, p. 127].
- *Menus, 30 people.* Those using menus that promoted predicted items took 3.7 seconds to pick a new item, against 2.9 with plain menus [5, pp. 130–131]. Nothing was hidden here; items were only copied to the top.
- *Websites, 179 people.* On desktop, hidden navigation was used in "only 27% of the cases", visible in 48% and partly visible in 50% [7].

**Product examples.** Word 2000 shortened its menus automatically. In a field study, "seven of the 20 participants had to be informed that the short menus were in fact adapting" [6, p. 7], after at least a month of use. The same study gave people a small menu set they chose themselves, one click from the full set, in the same order. Thirteen of 20 preferred it to both standard versions [6, p. 7].

**Where it is contested.**
- Nielsen calls the worry "groundless" [8], citing 1980s "training wheels" studies in which people who started with fewer features were later 52% faster on advanced tasks [9]. I read his summary, not the original papers.
- The PowerPoint study found lower awareness but **no** measurable slowdown on new tasks [5, p. 127].
- The website study compared different live websites, not two versions of one site [10], so site differences are mixed in with the effect.
- The Findlater experiments were short lab sessions.

My reading: starting small is well supported. Hiding *without a trace* is what hurts. Partly visible navigation was used about as often as fully visible navigation, though people rated it slightly harder (2.3 against 2.1 on a 7-point scale) [7].

**What it adds.** A measure neither file has: does the person know the hidden thing exists? The authors say it matters more in tools "where users are expected to mature into experts", less in tools used infrequently [5, p. 134]. The stance is meant for repeat-use tools, so this applies to it **more**, not less.

**Conflict, and which wins.** The stance wins on how much to show: one quiet entry point, not a filter panel. Awareness wins on whether any trace stays.

## 4. Cognitive accessibility: recognising beats working it out

**The idea.** For people with weaker memory, attention or reading, an unmarked or hidden control can end the task, not just delay it. The remedy is recognisable controls, familiar symbols beside words, and important things in view.

**Origin.** W3C, *Making Content Usable for People with Cognitive and Learning Disabilities* [11]. It is advice, not a standard: "Following this guidance is not required for conformance to WCAG", and it calls itself a draft.

**Key lines** [11]:
- "As soon as the user needs to discover the control or work out how to use it, some users will fail." (4.2.5)
- "Add familiar icons, images, and symbols to important content such as controls and section headings." (4.2.7)
- "Key content should be visible to users without needing to scroll the page or hover over content." (4.3.4)

**Examples.**
- *Comment box:* the Send button is not visible while typing, so the person "cannot see how to send her feedback" [11, 4.3.4].
- *Jewellery page:* links styled exactly like body text. Nine of 24 people never looked at the link; they stopped at the heading above it [12]. This is close to the Browse problem.

**Evidence on text and icons.** An experiment compared text, icons, and both together on buttons. In first use, "performance was best on the label-only and icon-label interfaces"; icons alone were "much poorer". But "perceptions of ease of use were consistently better for the icon-label interface" [13, abstract only]. So **text alone did not perform worse**. Adding an icon made it feel easier. Dropping the word was the real mistake.

**Evidence on faint controls.** In an eye-tracking test of 71 people, pages with weak button cues took 22% longer to search [12]. The authors also found when faint cues did no harm: few items, a standard position, and strong contrast with the surroundings. "Ideally … all three of those criteria should be met" [12].

**Where it is contested.** The W3C document also supports the philosophy: "Keep the interface simple", "five or less main choices on each screen", and extra choices may sit under a clear "more" link [11, 4.6.3]. It gives advice, not effect sizes. The eye-tracking tasks were single-page searches; the authors say the slowdown in whole tasks "would often be less than the 22%" [12].

**What it adds.** The general checks require cues but do not say when a faint one is enough. Nor do they say that a familiar symbol can *reduce* reading, so all-text is not automatically calmer.

**Conflict, and which wins.** Accessibility wins on whether something can be recognised. The stance wins on how loudly it is drawn and how many things get a symbol.

## 5. Seamful design: show the limits people must work around

**The idea.** Smooth interfaces hide the edges of what a system knows. Sometimes people need those edges to act well.

**Origin.** Matthew Chalmers and colleagues in Glasgow, from about 2002, developing a remark by Mark Weiser. So this is a reply from inside calm technology. "Seamful design involves deliberately revealing seams to users" [14].

**Examples** [14].
- *Survey map:* it showed where wireless coverage was good, so surveyors could decide where to go to send data.
- *Museum guide:* it showed each visitor as an exact point although the tracking was rough. Chalmers calls it "excessively seamless"; showing an area "might have been more useful".

**Where it goes wrong.** Chalmers warns that a seam may "merely be distracting and intrusive, or dangerous" [14]. The evidence is prototypes, not comparisons. A 2019 review concludes that the two approaches are "complements", not rivals [15].

**What it adds.** General check 2 covers progress, failures and active filters. It does not cover a result that *succeeded* but is partial, old or guessed.

**Conflict, and which wins.** Calm wins when knowing the limit would not change what the person does next. Seams win when it would.

## 6. Candidates

**D1. Ask who does the work now.** For each thing you remove or hide, say who now does its work: the software, nobody (it was not needed), or the person (by remembering, guessing, reading more or taking a step). If it is the person, put back the smallest cue that takes the work away again.
- *Check:* do the same task on both versions. Count steps, items opened and things you had to know already. Any increase on a common task fails.
- *Belongs to:* the stance, section 2, beside the removal test.
- *Source:* Tesler [1]; Norman [4, pp. 46–47]. *Confidence:* practitioner view; the counting check is my inference.
- *Bookmark manager:* Browse (guessing), rows (reading each one), bare date and location (decoding) and filters (remembering) all fail one question.

**D2. Hide the tool, keep its name in view.** When a capability leaves the resting screen, leave one quiet, named way in at the place where the need arises.
- *Check:* show only the resting screen to someone who has never used the tool, or to a fresh agent with no other context. Ask "what could you do here to narrow this down?" If they cannot name the hidden capability, it fails.
- *Belongs to:* the general checks, extending 1 and 12 beyond primary actions.
- *Source:* Findlater and McGrenere [5]; website study [7]. *Confidence:* experiment that hiding lowers awareness and use; the single named entry is my inference.
- *Bookmark manager:* a small "Filters" control in or beside the search box, not the filters themselves. In a terminal: one closing line naming the flag. By voice: a short offer after the answer.

**D3. Organise before you hide.** When useful things feel like too much, first group, merge, align and quieten them. Hide only what still competes.
- *Check:* make an organised version and a hidden version with the same contents, then run the common task and one occasional task on each. Keep the hidden version only if the common task improves and the occasional one can still be found.
- *Belongs to:* the stance. It would read: "Remove what has no use. Organise what remains. Then hide."
- *Source:* Norman [4, pp. 11–13, 46]. *Confidence:* practitioner view.
- *Bookmark manager:* date and location become one quiet, consistently placed details group instead of loose text.

**D4. Let a symbol replace reading, never the word.** Where people must repeatedly tell kinds apart, give each kind one familiar, quiet symbol or thumbnail beside its text. Give no symbol to things nobody needs to tell apart.
- *Check:* blur the text in ten mixed rows and sort them by kind; any wrong row fails. Then cover the symbols; the words must still identify everything.
- *Belongs to:* the general checks, extending 22.
- *Source:* W3C [11, 4.2.7]; Wiedenbeck [13]. *Confidence:* experiment for buttons (feels easier, not faster); my inference for list rows.
- *Bookmark manager:* folder shape, site icon and image thumbnail in one fixed column. No icons on every fact.

**D5. A faint control must earn its faintness.** Style a control like plain text only if the area has few items, it sits where people expect it, and it stands out from its neighbours. If any of the three is missing, give it a visible control shape.
- *Check:* mark all three yes or no from a screenshot. Then ask someone new to point to everything clickable; a missed control fails.
- *Belongs to:* the general checks, sharpening 1.
- *Source:* eye-tracking study [12]. *Confidence:* experiment for weak cues costing time; the three conditions are the authors' reading of three page pairs.
- *Bookmark manager:* Browse beside a boxed search field probably fails the third test, so it gets a quiet button shape.

**D6. Show the limit when it would change the next move.** If a result is partial, out of date or guessed, say so in a few words beside it, but only when knowing would change what the person does.
- *Check:* force a partial, a stale and a guessed result. If any looks the same as a complete, fresh, known one, and a person would act differently, it fails.
- *Belongs to:* the general checks, extending 2.
- *Source:* Chalmers [14]. *Confidence:* theory with prototype examples.
- *Bookmark manager:* if location is estimated, or search covers titles but not page text, show that at the result. I do not know whether either is true.

**D7. Let the person do the shrinking.** In feature-rich tools, start small, let people keep what they use, and put the full set one step away in the same order. Never shrink it silently.
- *Check:* from the reduced view, one action reveals everything in the same order, and one returns. Nothing disappears without the person's action.
- *Belongs to:* the stance, section 3.
- *Source:* McGrenere and others [6]. *Confidence:* one field study of 20 people, versions not tested in balanced order.
- *Bookmark manager:* a filter someone uses can be pinned beside search; the rest stay under "Filters". Skip this if there are only a few filters.

## 7. The most valuable one

**D1.** It repairs the exact sentence that goes wrong. "Would the job still be complete?" can be answered yes while the person quietly takes over the work. D1 catches all four of the owner's complaints with one question, works on any surface, and does not invite clutter, because "nobody, it was not needed" remains a valid answer.

Its evidence is weaker than D2's. If the owner prefers proof over reach, take D2 first. I recommend both: D1 in the stance, D2 in the general checks.

## 8. Looked at and rejected

- **Dense professional screens** (trading, aviation, clinical): both files already allow density. For clinical screens the evidence is real: a review reports nurses found data "twice as fast" on high-density screens with no loss of accuracy, provided the information is pertinent [16].
- **Dense East Asian web design:** contested. A 2021 study expected Japanese users to be quicker at finding contextual information; they "took overall significantly longer", more so on complex sites [17].
- **Illich, convivial tools:** the right question, who decides the purpose. "A purpose chosen by the user" [18] is largely covered by "never override a choice they already made". D7 is the usable part.
- **Participatory design:** a way of running projects, not a rule an agent can apply to a screen. Rejected from general knowledge; I opened no source.
- **Useful friction:** destructive and safety-critical steps are already outside the stance. Same limitation.
- **"Complex-looking things sell"** (Norman 2007): about shops, not repeat use.

## 9. What is still uncertain

- No source I found tested these ideas on a bookmark manager or on mixed list rows.
- Studies disagree on whether starting small helps or harms later learning.
- Nothing here measures calm. Whether D2, D4 and D5 keep the app calm needs the owner's eye on real screens.

## 10. Sources

1. [Tesler, The Law of Conservation of Complexity](https://www.nomodes.com/larry-tesler-consulting/complexity-law): fetched. The Saffer interview it cites: not fetched.
2. [Norman, Simplicity Is Highly Overrated, 2007](https://jnd.org/simplicity-is-highly-overrated/): fetched.
3. [Norman, Simplicity Is Not the Answer, 2008](https://jnd.org/simplicity-is-not-the-answer/): fetched.
4. Norman, Living with Complexity, MIT Press, 2011 (unofficial copy, not linked): fetched from a third-party copy; parts of chapters 1 and 2 read.
5. [Findlater and McGrenere, Beyond performance, 2010](https://www.cs.ubc.ca/labs/edapt/papers/findlater2010.pdf): fetched; most of it read.
6. [McGrenere, Baecker and Booth, CHI 2002](https://www.cs.ubc.ca/~joanna/papers/CHI2002_McGrenere.pdf): fetched.
7. [NN/g, Hamburger Menus and Hidden Navigation](https://www.nngroup.com/articles/hamburger-menus/): fetched.
8. [NN/g, Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/): fetched.
9. [NN/g, Training Wheels User Interface](https://www.nngroup.com/articles/training-wheels-user-interface/): fetched. Carroll's original papers: not fetched.
10. [NN/g, navigation study methodology](https://www.nngroup.com/articles/hidden-navigation-methodology/): fetched.
11. [W3C, Making Content Usable](https://www.w3.org/TR/coga-usable/): fetched; cited sections read.
12. [NN/g, Flat UI Elements Attract Less Attention](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/): fetched.
13. [Wiedenbeck, icons and labels, 1999](https://www.ingentaconnect.com/content/tandf/tbit/1999/00000018/00000002/art00002): abstract fetched; full paper not fetched.
14. [Chalmers, Seamful Design and Ubicomp Infrastructure, 2003](https://nearfieldarchive.org/_matthew/papers/ubicomp2003HCISystems.pdf): fetched.
15. [Inman and Ribes, "Beautiful Seams", CHI 2019](http://library.usc.edu.ph/ACM/CHI2019/1proc/paper278.pdf): fetched; abstract and opening read.
16. [Alexander and Staggers, review, 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC3018768/): fetched; density passages read. The original 1994 nurse study: not fetched.
17. [Baughan and others, CHI 2021](https://wildlab.cs.washington.edu/Publications_files/Baughan_Oliveira_CHI2021.pdf): fetched; abstract read.
18. [Illich, Tools for Conviviality](https://andymatuschak.org/files/papers/Illich%20-%20Tools%20for%20Conviviality.pdf): fetched; passages read.
