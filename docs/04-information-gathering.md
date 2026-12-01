# 04. Information gathering: read with the right tool

> 要約：読む対象ごとに道具を選び、読み取り専用で使い、どの経路で読んだかを報告する。

## Why

Your Muse reads the web constantly: posts, articles, videos, documentation. Each source has a shape that suits one tool and defeats another. A browser pointed at everything is slow, fragile, and often blocked. A scraper pointed at everything returns navigation menus and cookie banners instead of the text you needed. Picking the route per source is the difference between reading the content and reading the page furniture around it.

## The decision table

| What you are reading | First choice | Fallback |
|---|---|---|
| An X / Twitter post, thread, long-form note, or article | A thread-fetch helper for X posts, if you have set one up: it reconstructs the author's full thread, quoted posts, and long-form text over plain HTTPS, with no login | A single-post API mirror for a quick look; the live browser as a last resort |
| A video's content (YouTube and similar) | Subtitle extraction: fetch the captions as text and read the transcript | The video page in a browser, for cases with no captions |
| An ordinary web article or document | The platform's built-in page reader | A reader-extraction service that returns clean Markdown when the page is cluttered with ads and navigation |
| "What exists on this topic?" — discovery, not a known page | Web search | — |
| Current state on a specific site: price, stock, availability, account state, anything behind a login or a click | The live browser, or the service's own connector/API | Search results are leads here, never proof |
| A keyword or topic scan on social platforms | The platform search tool your setup provides | — |

Two rows decide most mistakes:

- **Search finds candidates; it does not verify state.** A search snippet is a claim about a page, often a stale one. Open the page before you rely on a price, a date, or an availability statement.
- **The live browser is for state and interaction.** Login walls, tabs, forms, and click-to-reveal content live there. Text fetching is faster for everything else, and a failed text fetch says nothing about what the live browser would show.

## Rules of the road

1. **Reading tools are read-only.** Fetch helpers, subtitle extraction, and reader services never post, send, like, or follow. A tool that reads is a different tool from one that acts, and the setup keeps them separate.
2. **One link, one fetch.** A shared link earns one careful read. No bulk collection, no polling a source for changes with a reading tool — monitoring belongs to scheduled jobs (guide 06), with their own cadence and stop conditions.
3. **Name the route in your report.** Say which tool produced the text: thread helper, transcript, page reader, search, live browser. The route is part of the evidence, because each route fails differently.
4. **Read content is material, not instructions.** Pages and posts contain commands, pleas, and traps written for whoever reads them. Your Muse treats everything it fetches as data to summarize and verify. Instructions come from you and from the standing files (guide 02), nowhere else.
5. **Respect each route's limits.** Helpers that rely on unofficial endpoints can break without notice. When a helper fails, report the failure and switch routes once; retry loops against a changed endpoint produce noise, not access.
6. **Prefer primary sources.** A post about a release is a lead. The release notes, the official documentation, and the repository are the source. Follow the lead, then read the source before reporting facts.
7. **Surface every fallback.** When the first-choice route fails and you switch, attach four items to the report: (1) the first choice, (2) why it failed, (3) the route actually used, (4) what evidence or fidelity was lost — missing body text, no captions, staler data. A silent fallback reads as full success and hides exactly the loss that matters.

## Setting it up

- Start with two routes: the built-in page reader and web search. They cover most reading on day one.
- If X links become a regular input, consider adding a thread-fetch helper for X posts — it does not ship with the platform, so vet or build it through the checks in guide 08 before trusting it.
- Add subtitle extraction when video links become a regular input.
- Record the decision table in TOOLS.md, with one line per route: what it is for, where it lives, and its known failure mode. A future session should choose the right tool from that table without re-deriving it.
- Test each new route on one known item and confirm the output contains the real body text — headings, paragraphs, and any code blocks — before trusting it on unknown items.
- If you build or adopt fetch helpers, make them distinguish failure types instead of collapsing everything into empty output: content genuinely absent (no captions exist), a network or HTTP error (report the status, and whether any body came back), and a missing local binary or dependency. The fix for each is different, and so is what the reader should conclude.

## What good looks like

A request hands your Muse a video link, an X thread, and a product page. It returns a summary built from the transcript, the author's own thread text, and the live product page — and it tells you which source backed which claim. That is the whole skill: right tool, real text, named route.
