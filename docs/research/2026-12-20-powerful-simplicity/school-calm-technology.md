# Calm Technology

## 1. In one paragraph

**Calm Technology asks how much of your attention a tool deserves, not how much of your screen it deserves.** Mark Weiser and John Seely Brown developed the idea at Xerox PARC in [1995](https://calmtech.com/papers/designing-calm-technology) and [1996](https://calmtech.com/papers/coming-age-calm-technology). They anticipated a world where one person would live among many computers. If each demanded attention like a personal computer did, the result would be intolerable. Their alternative was technology you could remain aware of without consciously attending to it, examine when necessary, then comfortably ignore again. Amber Case turned this into [eight design principles](https://calmtech.com/) in 2014, published a [book](https://calmtech.com/book.html) in 2015 and launched the [Calm Tech Institute](https://www.calmtech.institute/calm-tech-principles) in 2024. The most interesting part for Ben: **sometimes adding information makes an interface calmer.**

## 2. Its ideas

### The original insight: distinguish attention from awareness

Think about driving. You hear the engine without deliberately listening to it. An unfamiliar noise immediately attracts your attention. You investigate, decide whether anything needs doing, then return to driving.

Weiser and Brown call everything you're sensitive to without consciously attending to it the **periphery**. This isn't necessarily the edge of a screen, and it certainly doesn't mean unimportant.

> “A calm technology will move easily from the periphery of our attention, to the center, and back.”

Their famous example was artist Natalie Jeremijenko's **Dangling String**. An eight-foot plastic string hung from a motor connected to PARC's Ethernet network. Little traffic produced an occasional twitch; heavy traffic made it whirl audibly. People working nearby developed a sense of network activity without opening a monitor or reading numbers. [Original description](https://calmtech.com/papers/designing-calm-technology)

They also valued **locatedness**: the comfortable feeling of knowing what's happening around you. An office window lets you notice colleagues leaving for lunch without anyone explicitly notifying you. A solid wall would be visually simpler but leave you less informed. [1996 paper](https://calmtech.com/papers/coming-age-calm-technology)

### Case's eight principles

The headings below are [the Institute's wording](https://www.calmtech.institute/calm-tech-principles). The software examples are my applications of [Case's explanations](https://calmtech.com/), not claims that she endorsed those products.

**1. “Require the smallest possible amount of attention.”**

Don't make someone repeatedly supervise a job the machine can reliably perform.

*Example:* [VS Code's editor, Auto Save](https://code.visualstudio.com/docs/editing/codebasics#_save-auto-save). Enable it and files can save automatically after a delay or when you leave an editor. The writer no longer needs to remember a maintenance ritual. The option remains configurable because automatic saving isn't right for every workflow.

**2. “Inform and create calm.”**

Give people enough information to stop wondering whether everything is all right. Silence isn't reassuring if you cannot distinguish success from a broken connection.

*Example:* [Google Docs, document title bar](https://support.google.com/docs/answer/6388102?hl=en). The cloud-shaped document status control lets you check whether the document is available offline and obtain an explanation if it isn't. You don't need to leave the document to investigate.

**3. “Make use of the periphery.”**

Provide a small signal that can become a detailed explanation when the person chooses.

*Example:* [iPhone Lock Screen notifications](https://support.apple.com/en-us/108781). You can notice that something arrived, press and hold to inspect it and use available quick actions, or leave it alone. The value is the range of attention available, not the mere existence of notifications.

**4. “Amplify the best of technology and the best of humanity.”**

Let machines handle recall, repetition and computation. Leave people room for judgment, intent and exceptions. Case puts it particularly well: “Humans shouldn't act like machines.”

*Example:* [VS Code's IntelliSense suggestion list](https://code.visualstudio.com/docs/editing/intellisense). The editor looks up possible completions and filters them as you type. You choose which one expresses your intention. The editor needn't turn every suggestion into a conversation.

**5. “Communicate without speaking.”**

A sentence isn't always the most natural way to convey a state. Consider a sound, a change in shape, a vibration or the behaviour of the object itself.

*Example:* [Case's illustrated Roomba example](https://calmtech.com/images/products/roomba-example-calm-technology.png). She describes a vacuum whose completion chirp sounds happy and whose trouble tone sounds sombre, supplemented by status lights. You can hear that something happened while doing something else. [Her account](https://calmtech.com/)

This isn't permission to make a sound or colour the *only* way to discover an important failure.

**6. “Still work when it fails.”**

Ask what useful part of the product can survive a missing dependency. An excellent error message is second-best to preserving the activity.

*Example:* [Google Docs, offline editing](https://support.google.com/docs/answer/6388102?hl=en). With offline access configured and the document available locally, losing connectivity doesn't have to end the writing session. The qualification matters: this isn't guaranteed for every document or browser.

**7. “The minimum tech needed to solve the problem.”**

Sometimes remove the machinery rather than designing a beautiful way to hide it.

*Example:* [Git's short status output](https://git-scm.com/docs/git-status#_short_format). `git status --short` identifies changed files and their state in compact, consistently structured lines. For someone who knows the notation, answering “what changed?” requires neither a dashboard nor an interactive session.

**8. “Respect social norms.”**

Consider the people around the user, the expectations they bring and what an otherwise convenient feature might reveal or interrupt.

*Example:* [iPhone Lock Screen, Show Previews](https://support.apple.com/en-us/108781). Deciding whether notification contents appear before unlocking is also deciding what someone beside you can read. A notification is part of a social situation, not just a rectangle on your phone.

## 3. What it looks like across surfaces

These are design applications of [the original papers](https://calmtech.com/papers/coming-age-calm-technology) and [Case's principles](https://calmtech.com/), not prescribed layouts.

| Surface | A calm design would… |
|---|---|
| Desktop | Let a background export update a familiar status area. Open it for progress, cancellation and details. Interrupt only when a decision cannot wait. |
| Phone | Let someone follow a delivery without repeatedly reopening the app. Distinguish “still travelling” from “the driver needs your answer.” |
| Terminal / CLI | Produce a stable result, reserve detailed logs for inspection and avoid printing a new line for every heartbeat. Preserve a clear failure and exit status. |
| Voice | Acknowledge a routine command briefly, perhaps with a tone. Speak when ambiguity, consequences or the absence of another accessible channel require words. |
| Dense all-day tool | Preserve familiar positions and live readings so the operator learns what normal looks like. Make exceptional changes conspicuous without repeatedly rearranging everything. |

The authors explicitly limited their ambition: **“Not all technology need be calm.”** Their example was a video game whose purpose is excitement. The broader lesson is that concentration, excitement and active engagement can themselves be the desired experiences. [1996 paper](https://calmtech.com/papers/coming-age-calm-technology)

## 4. Where it goes wrong

**Calm becomes paternalism.** In her 2006 paper [*Moving on from Weiser's Vision of Calm Computing*](https://oro.open.ac.uk/5253/1/rogersUbicomp06.pdf), researcher Yvonne Rogers challenged the ambition to create environments that anticipate people's needs and act on their behalf. She proposed shifting from “proactive computing to proactive people.” A tool that helps someone explore, understand or learn may be better than one that silently decides for them. Her criticism targets the broader vision of ubiquitous automation, not every peripheral indicator.

**Quiet becomes invisible.** A subtle change that a person cannot perceive isn't peripheral awareness; it's missing information. Conversely, making a screen reader announce every minor update can turn a visually quiet application into a noisy one. The [W3C's status-message guidance](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) explicitly warns about applications becoming too “chatty” and recommends user testing.

**Awareness becomes surveillance.** Weiser and Brown admired an always-on video connection between distant workplaces because it gave people a sense of what was happening elsewhere. Read their [multicast example](https://calmtech.com/papers/coming-age-calm-technology) alongside Case's [social-norms principle](https://calmtech.com/). My inference: the pleasant feeling of being informed about colleagues must be weighed against their experience of being continuously observable.

**Calm becomes an aesthetic excuse.** Neither a sparse screenshot nor an absence of notifications demonstrates that someone can work without unnecessary interruptions. The original paper's conclusion explicitly entertains the possibility that *more* information can be calming. [1996 conclusion](https://calmtech.com/papers/coming-age-calm-technology)

## 5. Against the draft

**Already present.** Ben's draft is particularly close on letting complexity recede, preserving the route back, keeping consequences visible, allowing density when comparison demands it and letting the status itself open the relevant controls. The general `bc-design` principles already cover accessible status, error recovery, purposeful motion and discoverability.

**What's missing is the design of attention over time.** The draft asks what a person needs to see together. Calm Technology adds a second question:

> What should they be able to stop thinking about without losing touch with it?

Consider a writer whose document is syncing. Ben's draft makes a strong case for giving the writing room. Calm Technology asks what happens over the next forty minutes: does the writer trust that saves are happening? Can they inspect the latest save? Will they learn about a failure before closing the laptop? Can they continue writing offline? [Case's principles](https://calmtech.com/)

**Where they disagree:** Ben enjoys unapologetically large elements and empty space. Calm Technology is indifferent to both. A small permanent indicator might be preferable to another expanse of white. A supporting view might deserve to remain open because its familiar background activity reassures someone, even when they aren't deliberately comparing anything. And where Ben likes complexity beautifully concealed, Case's seventh principle asks whether that complexity deserves to exist at all. [Institute principles](https://www.calmtech.institute/calm-tech-principles)

I'd retain Ben's spatial philosophy and add the school's temporal one. They answer different questions.

## 6. Candidates for Ben to pick

**C1 [stance]** Identify what the person should be able to stop thinking about while still knowing that everything is all right.

**C2 [stance]** Give ongoing work a familiar, inspectable signal that can stay in the background, become the focus and recede again without disturbing the main task.

**C3 [stance]** Prefer a persistent change in the thing affected to a separate notification announcing that it changed.

**C4 [everyone]** Before interrupting someone, identify what they need to do now and what would go wrong if they noticed later.

**C5 [everyone]** Make important changes perceptible through the supported interaction modes without announcing every intermediate update.

**C6 [everyone]** When a dependency fails, preserve whatever useful work can safely continue and distinguish local progress from confirmed completion.

**C7 [stance]** Before hiding a complicated feature, consider whether removing the feature or automating its mechanical steps would serve the intention better.

**C8 [stance]** Keep background information visible when its familiar presence saves the person from repeatedly checking on it, even if the screen would look cleaner without it.

**C9 [everyone]** Check what the interface interrupts or reveals to people nearby, not just what it communicates to its operator.

**C10 [stance]** Review a representative stretch of ordinary use and remove demands for attention that a still screenshot would never reveal.

## 7. Sources

- [Weiser & Brown — Designing Calm Technology (1995)](https://calmtech.com/papers/designing-calm-technology)
- [Weiser & Brown — The Coming Age of Calm Technology (1996)](https://calmtech.com/papers/coming-age-calm-technology)
- [Calm Technology — bibliography and publication dates](https://calmtech.com/papers)
- [Amber Case — principles, examples and notification patterns](https://calmtech.com/)
- [Calm Tech Institute — principles and history](https://www.calmtech.institute/calm-tech-principles)
- [Yvonne Rogers — Moving on from Weiser's Vision of Calm Computing (2006)](https://oro.open.ac.uk/5253/1/rogersUbicomp06.pdf)
- [W3C — Understanding Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [VS Code — Basic Editing](https://code.visualstudio.com/docs/editing/codebasics) and [IntelliSense](https://code.visualstudio.com/docs/editing/intellisense)
- [Google — Offline document editing](https://support.google.com/docs/answer/6388102?hl=en)
- [Apple — iPhone notifications](https://support.apple.com/en-us/108781)
- [Git — git-status](https://git-scm.com/docs/git-status)