# Clear cues: when is quiet too quiet?

## 1. In one paragraph

Quiet is too quiet when someone has to read or test things to learn what they are. A cue can be small if it differs from its neighbours and its neighbours are alike. So the way between "text everywhere" and "bloat" is **contrast, not quantity**: calm the surroundings, then spend one plain difference where a decision happens. I found no universal minimum size for a cue. A difference may need to be much bigger to be seen at a glance than when you look straight at it, which is a trap for designers who stare at their own screens.

### When does an icon on every row help, and when is it noise?

**It helps when** the list mixes kinds, the kind helps the person choose, and the marks are few, simple and clearly unlike each other.

**It is noise when** most rows carry the same mark, or the marks are detailed or alike. It adds little when the person knows the exact name.

The best direct evidence is Byrne's file-finding experiment: 45 students, 1993, monochrome icon grids. Mean search times ([Tables 1 and 2](https://acs.ist.psu.edu/misc/dirk-files/Papers/HCI-GUI_Icons/Byrne_interchi93.pdf)):

| Situation | Simple icons | Complex icons | Blank rectangles |
|---|---|---|---|
| Target's icon is unique on screen | 3.06 s | 3.87 s | 3.89 s |
| Half the items share its icon | 4.20 s | 4.45 s | 3.89 s |
| Person was given the exact file name | 3.40 s | 3.78 s | 3.36 s |

Byrne concludes: "for icons to be effective aids to visual search, they must be simple and easily discriminable." Complex ones "seem to clutter the display with information that users are unable to employ to their advantage."

Limits: there was "no overall effect for icon type"; the gains depended on the situation. I found no study comparing icons on every row with icons on some rows.

## 2. The schools

### Norman: signifiers

**Idea and origin.** An action being possible is not enough; something must show that it is possible, and where. Norman brought Gibson's "affordance" into design, then corrected how designers used it: "Forget affordances: what people need, and what design must provide, are signifiers." [2008](https://jnd.org/signifiers-not-affordances/) On "Browse", an earlier essay is direct: "Words alone cannot solve the problem, for there still must be some way of knowing what action and where it is to be done." [Affordances and Design](https://jnd.org/affordances-and-design/)

**Example.** NN/g made a jewellery site's *Shop Pearl* link look like ordinary text. "9 of the 24 participants" stopped at the subheading "and never looked at the text link." [NN/g, 2017](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/)

**Evidence and limits.**

- In that study (71 people, nine page pairs), weak cues took "22% more time". But three pairs showed no difference in gaze. One used links in a contrasting colour. The other two had little content, a standard layout and targets that stood out. NN/g advises: "all three of those criteria should be met, not just one or two."
- NN/g timed finding one target, and says the slowdown for a full task "would often be less than the 22% we measured". It adds: "Flat design isn't the enemy — weak or absent signifiers are." [Response to critics](https://www.nngroup.com/articles/response-criticisms-flat-design/)
- [Burmistrov et al., 2015](https://www.flatisbad.com/publications/Burmistrov-INTERACT15.pdf) found more missed clickable items on flat pages (35.8% against 26.0%) and more false alarms (28.0% against 16.6%). It is weaker evidence: 20 students, different websites in each condition, and flat pages were faster in total because they held less.

**Adds.** `principles.md` 1 already asks whether newcomers can find actions. New here: when bare text is enough.

**Conflict.** The stance shows frequent actions "quietly". Quiet wins where NN/g's conditions hold; otherwise the signifier wins.

### Pirolli and Card: information scent

**Idea and origin.** People judge what lies behind a link from the small cues in front of it. The theory came from Xerox PARC in the 1990s. A paper co-written by Pirolli defines scent as "the imperfect, subjective perception of the value and cost of information sources obtained from proximal cues, such as Web links, or icons representing the content sources." [Chi et al., 2001](https://cs.fit.edu/~pkc/apweb/related/chi-chi01.pdf)

**Example: hidden menus.** NN/g tested 179 people on six live sites. On desktop, people used hidden menus in "only 27% of the cases", visible ones in 48%, and "combo" menus, which show some links and hide the rest, in 50%. On phones it was 57% hidden, 86% combo. One reason given: the menu icon or label "doesn’t usually tell people what’s inside it". [NN/g, 2016](https://www.nngroup.com/articles/hamburger-menus/)

**Example: search results.** In [Woodruff et al., 2001](https://web.mit.edu/rruth/www/Papers/2001-CHI-Thumbnails.pdf) (18 PARC staff), thumbnails beat text for finding a picture. Plain thumbnails tended to be worst for finding a person's homepage, where the name mattered. For shopping and medical questions, nothing differed.

**Limits.** The menu study appears to compare different live sites, so site design may explain part of the gap (my reading). And scent cannot help something nobody sees.

**Adds.** The stance lets controls contract before hiding. New here: leave a real *sample* of what is hidden.

**Conflict.** For anything a newcomer would not guess exists, the sample beats "hide before cluttering". For rare or expert settings, hiding wins.

### Tufte: smallest effective difference, and layering

**Idea and origin.** Make each distinction as subtle as it can be while it still works, and put different kinds of information on visibly different levels. The books are *Envisioning Information* (1990) and *Visual Explanations* (1997). I could check the famous wording only in [a reader's notes](https://blas.com/visual-explanations/): "Make all visual distinctions as subtle as possible, but still clear and effective." The layering chapter I read in a scan (unofficial copy, not linked).

**Examples.** Tufte criticises a map whose elements are "at the same visual level with equal values, equal texture, equal color". A more detailed map reads better because its layers differ (p. 58). An all-text list shares the first map's fault: nothing is loud, yet nothing is separated (my inference). He also quotes the mapmaker Imhof: large areas "do their work most quietly", letting small bright areas stand out, if they are "muted, grayish or neutral" (p. 63).

**A warning about the obvious fix.** Tufte says "avoid surrounding words by little boxes" (p. 62), and NN/g counted outlined "ghost" buttons as weak signifiers. This suggests a faint fill or accent colour for "Browse", not a thin outline. That is my inference; neither source compared them.

**Contested.** Tufte argues from examples. In [Bateman et al., 2010](https://vis.csail.mit.edu/classes/6.859/readings/pdfs/Bateman-UsefulJunk.pdf) (20 people), accuracy on heavily illustrated charts "was no worse than for plain charts", and recall weeks later was better. Those were charts, not daily tools.

**Adds.** `principles.md` 8 covers hierarchy. New here: pay for a cue by calming its surroundings.

**Conflict.** Little; it is the stance's natural ally. But "effective" must be tested, not assumed.

### Bertin: visual variables, and later vision research

**Idea and origin.** Position, size, lightness, texture, colour, orientation and shape do different jobs. "Selective" ones let the eye pull out a whole group, for questions such as "Where is a given category—the beech trees?" [Sample chapter](https://www.esri.com/content/dam/esrisites/en-us/esri-press/book-pages/sample-page/semiology-graphics-diagrams-networks-maps.pdf) Bertin (1967; English 1983) relied on introspection and "makes no attempt to provide any empirical data support." [Green](http://graphics.stanford.edu/courses/cs448b-06-winter/papers/Green_Towards.pdf)

**Later evidence.**

- [Wolfe and Horowitz, 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC9879335/) list colour, motion, orientation and size as "undoubted" guides of attention, shape as "probable", letter identity as "doubtful" and semantic category as "probably not". So a row's wording does not make "folder" jump out (my inference).
- They add that a target stands out more as it differs from its neighbours "and with the homogeneity of the distractors".
- Bertin said shape is never selective. Green says research contradicts him, but that solid squares, circles and triangles are too alike.
- Telling two tilts apart takes 1° to 2° "under focused attention" but about 12° to 15° at a glance (Green, citing Bergen and Julesz, 1982). Those numbers apply to tilt only.

**Examples.** NN/g marked list items, such as rising and falling shares, by text, colour, icon or both. Across four mobile pages and 96 people, text alone took 22 seconds and colour plus icon 14. [NN/g](https://www.nngroup.com/articles/visual-indicators-differentiators/) These were clicks on screenshots, and people were told what to find. In a terminal, `ls -F` adds "/" to directories and "nothing for regular files": the common kind stays bare. [GNU manual](https://www.gnu.org/software/coreutils/manual/html_node/General-output-formatting.html)

**Adds.** A way to choose a cue, not merely demand one.

**Conflict.** Colour is a strong cue and calm design rations it. Try position first, then shape plus a modest colour where kind matters.

### Icons with and without words

[Leung et al., 2009](https://www.cs.ubc.ca/~joanna/papers/BIT2009_Leung_McGrenere_Graf.pdf) asked 36 people, half aged 65 or over, what unfamiliar phone icons meant. Correct answers: icon alone 45%, icon with label 78%, **label alone 79%**. They report a similar result from Wiedenbeck (1999, 60 students).

So an icon beside "Browse" would probably not explain it better. Making it look like a control might. Icons earn their place in *finding* things, which is a different job. Practitioners object to blanket use too: "if everything has an icon, nothing stands out." [Prokopov on macOS Tahoe menus](https://tonsky.me/blog/tahoe-icons/)

## 3. Candidates

**S1. Judge cues at a glance, not by staring.** Show the screen at real size for about a second, then ask what can be pressed and which rows are folders.
- *Check:* a person new to the screen answers correctly. An agent can only approximate this with a small or blurred screenshot, and must say so.
- *Home:* general checks (sharpens 1, 8 and 22). *Source:* Green; Wolfe and Horowitz. *Confidence:* established theory; the one-second figure is my inference.
- *Bookmark manager:* tests Browse and the row kinds before anyone argues about style.

**S2. Pay for a cue by quieting its neighbours.** Before making something louder, make what surrounds it plainer and more alike. Then give it one clear difference.
- *Check:* list everything nearby that shares the cue's colour, weight or shape. Anything with a different meaning fails.
- *Home:* stance. *Source:* Wolfe and Horowitz; Imhof in Tufte. *Confidence:* established theory; use in interfaces is inference.
- *Bookmark manager:* bring dates, addresses and places to one quieter, still readable level, so titles and one accent carry the screen.

**S3. Leave a button as bare text only when it has space, sits where people expect it, and contrasts with ordinary text.** Otherwise give it a shape or fill.
- *Check:* replace every word with grey bars. Can someone still point to the controls?
- *Home:* general checks (extends 1). *Source:* NN/g flat study. *Confidence:* experiment, but the conditions were noticed afterwards, not tested separately.
- *Bookmark manager:* Browse gets a faint fill or the accent colour.

**S4. Mark kind on rows only when kinds are mixed and kind helps someone choose.** Use a few simple, unlike marks in one fixed place. Leave the commonest kind plain or give each item its own useful picture.
- *Check:* count marks in a real list. It fails if one generic mark covers half the rows or more, or if two marks are confused in S1's test.
- *Home:* general checks. *Source:* Byrne; NN/g list study. *Confidence:* experiment for simple, distinct marks; leaving the commonest plain is inference.
- *Bookmark manager:* a solid shape for folders, site icons for websites if legible, and no generic mark in a list holding only websites.

**S5. If people look for a thing by its appearance, show the thing. If by its name, show the name.**
- *Check:* ask how someone would describe the item they want. If they describe its look and the row shows only words, it fails.
- *Home:* stance. *Source:* Woodruff et al. *Confidence:* experiment on 18 people; use for bookmarks is inference.
- *Bookmark manager:* images get a small thumbnail, which also marks their kind. Websites keep the title first.

**S6. When you hide a set, leave a sample showing.** Keep a named way in, plus one or two real members where the need arises.
- *Check:* with everything closed, a newcomer names two things they could do there. "More" or a bare symbol fails.
- *Home:* stance (amends "hide before cluttering"). *Source:* NN/g menu study; Chi et al. *Confidence:* experiment for menus; filters are inference.
- *Bookmark manager:* keep a small "Filters" by the search box; when search has focus, also show "Images" and "Folders". In voice, offer one real example of a refinement.

**S7. Use position before marks for repeated facts.** Give each fact one steady place. Add a word or symbol only if the bare value could be mistaken.
- *Check:* show one row alone and ask what each value means. "Date added or date taken?" is a failure.
- *Home:* general checks (extends 9). *Source:* Green: data in spatial positions is perceived "far more easily than those coded in nonspatial ones". *Confidence:* established theory; use in interfaces is inference.
- *Bookmark manager:* dates align in one column; "Added 12 Mar" if two dates are possible; "Lisbon" may need nothing. No calendar or pin icon on every row by default.

**S8. Do not use an icon to repair an unclear control.** Fix the word or the shape. If space forces a choice, keep the word, except for symbols your users demonstrably know.
- *Check:* cover the icon; if nothing is lost in meaning or finding, remove it.
- *Home:* general checks. *Source:* Leung et al. *Confidence:* experiment, first use only.
- *Bookmark manager:* Browse stays a word.

**Limit on all eight:** colour alone is never enough (`principles.md` 5), and quieter text must still meet contrast (6).

## 4. The most valuable one

**S2.** It answers the owner's dilemma instead of splitting the difference. It explains how an all-text screen can be calm and still hard to use, because everything is equally quiet, and it adds clarity by removing. S1 should travel with it as the proof.

**Recommendation for the owner to decide:** take S1, S2, S3, S4 and S6. Use S5, S7 and S8 as supporting examples. S6 is the one real amendment to the stance; nothing here argues for abandoning it.

## 5. Looked at and rejected

- **Realistic, 3D-looking controls:** the evidence supports clear cues, not realism.
- **Icons on everything:** no support found, and Byrne shows when icons fail.
- **Data-ink maximising:** already handled in `principles.md` 13.
- **"Useful junk" decoration:** helps people remember charts, not use daily tools.
- **Bertin's full table of variables:** partly corrected since, and too abstract to follow.
- **Norman's social signifiers (traces of other people):** little use in a private collection.

## 6. Sources

**Fetched** (relevant parts read; links above): Norman (two essays); NN/g (four articles: consultancy reports, not peer reviewed); Burmistrov 2015; Byrne 1993; Leung 2009; Woodruff 2001; Chi 2001; Wolfe and Horowitz 2017; Green; Bertin sample chapter (his list of variables comes from Green); Tufte, *Envisioning Information*, pp. 37–65; Bateman 2010; Prokopov; GNU manual; reader's notes on *Visual Explanations* (secondary).

**Not fetched or unreadable:**

- Pirolli and Card, "Information Foraging", 1999: no readable text
- Tufte, *Visual Explanations*: no readable text
- [Wiedenbeck, 1999](https://www.tandfonline.com/doi/abs/10.1080/014492999119129): blocked; reported through Leung
- Bergen and Julesz, 1982: reported through Green
- Norman, *The Design of Everyday Things*: not opened

**Still unknown:** the smallest cue that works in this app. Only a glance test on its real screens and themes will settle that.
