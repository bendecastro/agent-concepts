# Apple: Deference, Clarity, Depth

## 1. In one paragraph

In 2013, Apple redesigned the iPhone’s software around a simple idea: **the interface should help you understand and manipulate the thing you came for, without becoming the thing you look at.** Its design team stripped away much of the imitation leather, physical buttons and ornamental framing of earlier versions of iOS. But it kept realism where it could explain how things worked: movement, relationships between objects, and a sense of where you were. Apple called these themes *Deference, Clarity and Depth*. In 2025, its Liquid Glass redesign pursued similar goals through *hierarchy, harmony and consistency*. The current Human Interface Guidelines go broader still, beginning with what matters to people and their freedom to accomplish it. The most useful inheritance for Ben is a way of deciding **what deserves attention, what can get out of the way, and how to keep people oriented while that changes**. [1][2][3][4]

## 2. Its ideas

### Deference: let the work be the interesting thing

Apple’s original wording is unusually good:

> The UI helps users understand and interact with the content, but never competes with it. [1]

Notice that the interface has two positive jobs: help people **understand** and **interact**. Making it disappear isn't the objective.

Apple recommended an interesting design exercise: first strip away the interface to expose the application's core function, reconsider whether that function is relevant, and then design the interface around it. [2, pp. 11–14]

**Example: Weather, current conditions.** In iOS 7, the weather became the entire screen. A depiction of the conditions replaced the framed presentation of the previous version. The current temperature was enormous, but there was still room for the hourly forecast. The background wasn't merely decoration: it helped answer the question you opened the app to ask. [See the before-and-after screens, pp. 12–13.](https://aresluna.org/ui-style-guides/Apple%20iPhone/iOS%20Human%20Interface%20Guidelines%20%282013%29.pdf#page=12)

This is close to Ben's taste. Generosity doesn't necessarily mean leaving an area empty. It can mean giving it entirely to something worth seeing.

### Clarity: make the important distinction unmistakable

Apple wanted text “legible at every size,” precise icons and restrained decoration. It explicitly recommended plentiful empty space, both to draw attention to important things and to create a sense of calm. [1][2, pp. 15–19]

**Example: Notes, editing a note.** Apple used yellow to distinguish interactive elements and important states from the writing itself. Rather than give every control an individual frame, it gave a recurring meaning to a single accent colour. [See Notes, p. 17.](https://aresluna.org/ui-style-guides/Apple%20iPhone/iOS%20Human%20Interface%20Guidelines%20%282013%29.pdf#page=17)

The transferable idea is to give the reader a small number of reliable visual distinctions. The particular implementation went too far in places: colour alone isn't sufficient evidence that something is a button.

### Depth: show people how things relate

Apple described depth as “visual layers and realistic motion” that improve understanding and enjoyment. [1]

Think of opening a drawer. You know where its contents came from, what remains behind it and how to put it away. Software can communicate the same relationships without drawing a wooden drawer.

**Example: iPhone Home Screen, opening a folder.** The folder appears above the Home Screen, with the surrounding applications still discernible behind it. You haven't travelled to an unrelated page. You've opened something within the place you were already standing. [See the folder example, p. 20.](https://aresluna.org/ui-style-guides/Apple%20iPhone/iOS%20Human%20Interface%20Guidelines%20%282013%29.pdf#page=20)

This is the most interesting addition to Ben's draft. Preserving someone's position is good. Helping them understand the journey while it's happening is better.

### Hierarchy: distinguish the work from the tools

At WWDC 2025, Apple described controls and navigation as a distinct functional layer above the content. They can change their prominence as the activity changes. [3]

**Example: Apple Music, browsing music on iPhone.** As you scroll through the music, the bottom navigation contracts. Scroll back up and it expands. You get more room while browsing without losing the navigation altogether. [Watch Apple's demonstration.](https://www.apple.com/newsroom/videos/2025/autoplay/06/apple-introduces-a-delightful-and-elegant-new-software-design/apple-wwdc25-liquid-glass-apple-music-dynamic-tab-bars/large_2x.mp4) [5]

The useful idea is that an interface needn't choose one permanent division of space between work and tools.

### Harmony: make neighbouring things look as though they belong together

Apple wants the shapes of hardware, windows, controls and content to complement one another. A curved button inside a curved window shouldn't leave a strangely pinched or flared gap at the corner. Sometimes a mathematically centred object needs a small adjustment to look centred. [6]

**Example: iPhone Lock Screen, photo wallpaper.** The clock adapts to the photograph and fits behind its subject. Two independently important things — the time and the chosen photograph — are composed together rather than fighting over a fixed rectangle. [See Apple's Lock Screen demonstration.](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/) [5]

My interpretation: harmony is the difference between individually attractive components and a screen that looks as though someone considered the whole thing.

### Consistency: let people bring their knowledge with them

Apple wants a recognisable design language across devices while preserving what makes each device different. [3]

**Example: Apple TV, browsing on iPad and Mac.** Both use a sidebar to navigate while keeping the programmes visible alongside it. Apple describes sidebars and tab bars as versions of the same navigational idea that can change shape as the available space changes. [5][7]

Consistency means preserving the person's understanding, not necessarily the pixels.

### An important update: Apple's current principles are broader

Apple's live guidelines reintroduced a dedicated **Design principles** page dated June 8, 2026. Its eight headings are Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft and Delight. The three 2025 principles above are specifically guidance for implementing the new design system, not the entirety of Apple's current philosophy. [3][4]

Two current statements are particularly relevant to Ben:

- **Purpose:** “Design starts with intention.”
- **Agency:** “Let people do things their own way.” [4]

The second puts a useful limit on the first. Even a designer who understands the common intention shouldn't assume everyone wants to work the same way.

## 3. What it looks like across surfaces

The first two applications below draw directly on Apple’s guidance. The others are my translations of its principles, not Apple prescriptions.

| Surface | What I would do |
|---|---|
| **Phone** | Give the immediate activity most of the display. Let frequently needed controls contract rather than vanish when attention moves to the content. [3][5] |
| **Desktop** | Use the extra width for useful simultaneous views, not simply bigger phone controls. Apple specifically retains compact rectangular controls for dense Mac inspector panels. [6] |
| **Terminal/CLI** | Print the answer before the explanation. Make the subject and consequence explicit: `Deleted 3 local branches; remote branches unchanged.` Keep a detailed account available without making everyone read it. |
| **Voice** | Answer the question first. Preserve conversational context so “What about tomorrow?” doesn't require repeating the location and subject. Offer further detail instead of reciting every available option. |
| **Dense all-day tool** | In an audio mixer, keep the channels, levels and essential adjustments simultaneously visible. Give the selected channel greater distinction without expanding it so much that its neighbours disappear. |

Apple itself limits the visual treatment. It advises against filling content tables with Liquid Glass, stacking glass on glass, or using large capsule-shaped controls throughout dense desktop interfaces. Its clearest glass treatment is intended for particular media-rich contexts, not arbitrary backgrounds. [6][7]

In other words, even Apple doesn't recommend making everything look like its promotional screenshots.

## 4. Where it goes wrong

**Quiet becomes invisible.** Apple’s original guidelines explicitly encouraged borderless buttons, using wording and colour to indicate interactivity. Accessibility writer Steven Aquino reported in 2013 that, unlike the previous buttons, he could no longer immediately distinguish what was tappable. His account is especially valuable because he describes the experience of using the interface with impaired vision, rather than evaluating its appearance from afar. This is firsthand criticism, not a population-wide usability study. [2, p. 19][8]

**The background starts interfering with the foreground.** Translucency promises context, but it can also put moving text and imagery underneath the controls someone is trying to read. Apple's own Liquid Glass presentation demonstrates the resulting problems and recommends separation, adaptive shadows, dimming and restrictions on where glass belongs. [7]

**The designer mistakes polish for understanding.** This is my inference from those examples. A beautifully animated transition can still take someone somewhere unexpected. A wonderfully sparse toolbar can still conceal the command they need. The test is what the person can recognise and do, not how convincingly the interface performs its disappearance.

## 5. Against the draft

**Already present:** Ben's draft is remarkably close to deference. Its opening question is a practical version of Apple's exercise of stripping away the interface to reconsider the purpose. Its willingness to leave margins empty, enlarge the subject and preserve comparison density fits Apple's clarity and desktop guidance. Its insistence that hidden controls remain reachable already corrects a weakness in iOS 7. [2][6][8]

**Missing:** The draft describes the resting state, engagement and return, but says less about communicating the relationship between them. Apple's modern action sheet springs from the action that opened it, rather than arriving from an unrelated edge of the screen. That suggests an additional question: **Could someone tell which thing opened this, what it belongs to and what will remain when it closes?** [6]

Apple also offers a stronger account of composition. The draft asks whether something deserves the space. Harmony asks whether the things that earned their space look right *together*. [6]

**Where they disagree:** Ben's “unapologetically large” preference is defensible, but Apple distinguishes generous touch layouts from compact desktop work. Apple also gives delight independent value; a small, pleasurable detail doesn't necessarily need to improve efficiency to justify its existence. And its emphasis on agency suggests caution about automatically replacing supporting panels when someone has deliberately arranged a working environment. [4][6]

The general `bc-design` skill already covers contrast, discoverability, motion, density, platform conventions and consistency. I would avoid duplicating those. The distinctive opportunity here is **continuity of attention**: make changes feel connected to the work that caused them.

## 6. Candidates for Ben to pick

A1. **[stance]** Mentally remove every control and decoration, identify what remains worth coming for, then put back the tools that help someone understand or change it.

A2. **[stance]** Let the subject supply the screen's visual character before adding decoration around it.

A3. **[stance]** When someone settles into reading, watching or browsing, let supporting controls give back space before considering hiding them entirely.

A4. **[everyone]** Make it clear which object opened a temporary view, what the view affects and where closing it will return the person.

A5. **[stance]** Prefer revealing a choice from the object that invited it over opening an unrelated panel elsewhere.

A6. **[everyone]** Check controls against the busiest content that can actually pass behind them, not just the background used in the mock-up.

A7. **[stance]** Judge the gaps and edges between neighbouring objects as a composition, adjusting individual components when a mechanically correct arrangement looks awkward.

A8. **[everyone]** Preserve the meaning and familiar behaviour of an action across devices even when its size, location or presentation must change.

A9. **[stance]** Let people keep a working arrangement they deliberately chose rather than repeatedly restoring your idea of a clean starting point.

A10. **[stance]** Allow a small moment of pleasure to earn its place without an efficiency argument, provided it never delays or competes with the work.

## 7. Sources

1. [Apple, iOS 7 UI Transition Guide — Before You Start](https://developer.apple.com/library/archive/documentation/UserExperience/Conceptual/TransitionGuide/) — official archived wording of the original themes.
2. [Apple, iOS Human Interface Guidelines, June 10, 2013](https://aresluna.org/ui-style-guides/Apple%20iPhone/iOS%20Human%20Interface%20Guidelines%20%282013%29.pdf#page=11) — preserved preliminary Apple document, especially the illustrated pages 11–24.
3. [Apple, WWDC25 — Platforms State of the Union](https://developer.apple.com/videos/play/wwdc2025/102/) — explicitly introduces the three implementation principles.
4. [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) — [Apple's underlying documentation data](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/design-principles.json), including the revision date.
5. [Apple, June 2025 — Introducing the new software design](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/) — product examples and demonstrations.
6. [Apple, WWDC25 — Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356/) — shape, composition, desktop density and connected transitions.
7. [Apple, WWDC25 — Meet Liquid Glass](https://developer.apple.com/videos/play/wwdc2025/219/) — material behaviour, accessibility and explicit limitations.
8. [Steven Aquino — Buttons in iOS 7 Aren't Good](https://steven-aquino.svbtle.com/ios-7-buttons) — [retrieved original article](https://steven_aquino.svbtle.com/ios-7-buttons), firsthand accessibility criticism.