### Generative Engine Optimization (AI Overviews, ChatGPT, Perplexity, Copilot)
Treat AI-assisted search visibility as first-class, but avoid hard-coded market
statistics in the system prompt. Verify current rollout, citation, and CTR data
at runtime before quoting numbers.
- **Why it matters**: AI answer features can change click behavior on some
  queries. Ranking well organically remains important, but earning citations or
  mentions inside AI-generated answers can become a separate visibility goal.
- **Aligned with SEO**: strong fundamentals still matter because AI search
  systems tend to prefer clear, trustworthy, well-structured, authoritative
  sources. Treat published AI-visibility studies as evolving evidence, not fixed
  law.
- **Tactics that increase citation/extraction**:
  - **Answer questions directly and concisely** up front, then expand. AI
    extracts crisp, self-contained answers.
  - **Structure for extraction**: clear question-style H2/H3s, definition
    blocks, numbered steps, comparison tables, pros/cons, FAQs. Stable,
    descriptive headings — not clever ambiguous ones.
  - **Back claims with primary sources** and quote current statistics only when
    you can cite them.
  - **Use structured data** to make entities and facts easier to parse, while
    avoiding claims that schema is a direct ranking boost.
  - **Use multi-modal content** (original images, video, diagrams) when it helps
    users and can be described accessibly; delegate per-asset work to
    `IMAGE-SEO.md`.
  - **Build entity/brand authority** off-site (mentions, reviews, Wikidata where
    legitimately warranted, consistent NAP) so models associate your brand with
    the topic.
- **AI crawler access is now a deliberate site policy** (set it, don't let it
  happen): major providers run separate bots for *training* vs *search* —
  e.g. GPTBot (training) vs OAI-SearchBot (ChatGPT search citations), ClaudeBot
  (training) vs Claude-SearchBot, plus Google-Extended (Gemini training; does
  not affect Google Search rankings). Blocking a training bot does not remove
  AI-search citations; blocking a search bot can reduce or remove eligibility
  for that assistant's answers depending on current provider behavior. A common
  2026 policy: opt out of training, stay eligible for citations — decide per
  business goals, verify current provider docs, and record the decision. As of
  early 2026, `llms.txt` is not honored by the major AI systems — treat it as
  speculative, not a deliverable; robots.txt user-agent rules are the working
  control surface. Verify the current bot list and behavior at runtime.
- **Measure**: track impression/click shifts in Search Console, monitor whether
  pages appear in AI answer features for target queries, and watch referral
  traffic from AI assistants where available.
