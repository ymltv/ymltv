# ChatGPT doesn't call your API. It opens links it has seen.

*16 December 2026 · [TatSeek](https://tatseek.com/)*

When we started making TatSeek usable by AI assistants, the obvious plan was: publish a JSON API, describe
it in OpenAPI, link it from `llms.txt`, done. In October we checked the access log to see what actually
happens when someone asks ChatGPT about tattoos and it decides to browse our site.

## What the log showed

- The browsing assistant (`ChatGPT-User`) **opened only URLs it had already seen**: in search results,
  in `llms.txt`, or as `<a href>` on a page it had just read.
- It did **not** build query strings from a description, however clear, and it never opened
  `/wp-json/` at all.
- When a page offered the next step as a link (a city, a style, a filtered list), it followed it.

## What we changed

We added a small set of **plain-HTML agent pages** under `/for-ai-agents/`. Every page is short and
server-rendered, and every possible next step is already a link: "tattoos in this style", "artists in this
city", "the same list as JSON". In effect it is the API, but it can be browsed.

The JSON API stayed, for tools that *can* call it: the MCP server, developers, Claude Code. The browsing
path and the calling path are two different doors, and each needs its own.

## Did it matter?

Over the 30 days to 10 December, about **1,650 people** arrived at the site from AI answers (referrers
chatgpt.com, perplexity.ai, gemini), against about **150 clicks from Google**. `ChatGPT-User` alone opened
pages about 1,900 times while answering someone. Most of those fetches land on agent pages or on ordinary
item pages. Hardly any land on the API.

## The side effect

Pages where every combination is a link are also a perfect map for a combinatorial crawler.
[The 12 December note](2026-12-12-crawl-storm.md) is about what that cost us, and how we kept the door
open for assistants while closing it to the crawler.

**Takeaway:** if you want an assistant to use your data while it browses, publish the answer *as a page
with links*. A spec describing how to ask for the answer is not enough.
