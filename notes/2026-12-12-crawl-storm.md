# A real browser walking every filter: how a crawl storm took a small site down

*12 December 2026 · [TatSeek](https://tatseek.com/)*

On 9 December, at 07:58 UTC, tatseek.com started answering **429 Too Many Requests**: the site, the API
and the MCP server all at once. The home page took 80 seconds to load. It was not a DDoS in the usual sense.
It was one crawler, patient and polite-looking, doing something that breaks most catalogue sites.

## What it looked like

- 1,295 requests in 10 minutes from **1,223 different IP addresses**. Blocking by IP was pointless.
- User agents of ordinary desktop browsers (recent Chrome and Firefox). It was a real browser, not a script.
- About 60 % of requests were API calls like `/api/v1/tattoos?city=…&style=…&subject=…`, each one a
  **combination that had never been asked before**. Every combination misses the CDN cache and
  lands on PHP.
- The Referer was our own agent page, `/for-ai-agents/tattoos/?…`. The bot had found the plain-HTML
  pages we publish for AI assistants and was following every link on them, multiplying filters as it went.

We build those pages on purpose: browsing assistants open only links they have already seen, so every
next step is a link. That is exactly what made them a perfect map for a combinatorial crawler.

## The fix that worked

A single Cloudflare custom rule, **Block** (not Challenge), for requests that are all of:

1. on `/api/` (or its alias), with **three or more** query parameters;
2. a user agent that starts with `Mozilla/` but does not mention a known bot or assistant;
3. not a verified bot;
4. a top-level navigation, judged by the `Sec-Fetch-Mode` header.

Why Block: an API has no human who can solve a challenge, and a person does not type three filters into an
API URL by hand.

## The mistake in the first version

The first version exempted `Sec-Fetch-Site: same-origin`, to keep our own pages and WebMCP working.
But the bot *was* a browser on our own pages, clicking our own links, so its requests were same-origin
too. The rule only started working once we exempted `Sec-Fetch-Mode: cors / same-origin / no-cors`
(scripts and WebMCP) and blocked `navigate` (following a link).

**Lesson:** "this request comes from my own page" does not mean "this request comes from my code".

## The second cause

Six minutes before the first 429, the host's Redis began refusing connections. The site degraded gracefully,
but without the object cache every expensive list was recomputed on every request. The crawl on top of that
used up the account's process limit. Once the bot was blocked, the hung processes finished and everything,
Redis included, came back.

*Update, 17 December: we had the causality backwards. The same Redis failure returned on 17 December at the same
minute, 07:52 UTC: the host restarts its shared Redis at that time, and our account loses the socket. That day the
bots were not even more numerous than usual. See "When it isn't the bots" in
[BOT-DEFENSE.md](https://github.com/tatseek-tattoo/agent-ready-website/blob/main/BOT-DEFENSE.md#when-it-isnt-the-bots-a-cache-that-fails-softly).*

## What we kept

- The same filter in `.htaccess`, so blocked requests get a 403 before PHP even if someone reaches the server
  by IP.
- No challenge on agent pages for clients that identify themselves. Unknown assistants acting for a person
  must still get through; the rule targets *browsers pretending to be people*.

The full defence set — how we later found a second bot by its forged Referer, the numbers, and copy-ready rules — is in
[BOT-DEFENSE.md](https://github.com/tatseek-tattoo/agent-ready-website/blob/main/BOT-DEFENSE.md).
