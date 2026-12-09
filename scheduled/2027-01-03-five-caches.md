# Five caches between a fix and the reader

*3 January 2027 · [TatSeek](https://tatseek.com/)*

"I deployed the fix, but the page still shows the old thing." On a WordPress site on shared hosting
behind a CDN, a change has to pass through five caches. Each of them has bitten us at least once.

| Layer | What it holds | How to clear it | The trap |
|---|---|---|---|
| **Page cache** (a WordPress plugin, files on disk) | Whole HTML pages | Plugin purge, *forced*: a normal purge can skip silently | A command-line script booted WordPress with `REQUEST_URI=/`, and its output was saved as the home page. Now CLI runs mark themselves "do not cache" and use a different URI. |
| **Host's reverse proxy** | Responses with `Expires` / `max-age` | Not from PHP, not by PURGE | It turns itself on from your own headers. HTML and Markdown now send `X-Accel-Expires: 0`. JSON is cached 5 minutes. |
| **Object cache** (Redis) | Transients: computed lists, "similar", statistics | `wp cache flush` | Deleting `_transient_*` rows in SQL does nothing when transients live in Redis. A popup kept showing stale "similar" items after every "reset". |
| **CDN edge** | API, agent pages, `llms.txt`, sitemaps for minutes to hours | Purge by URL | Fine for normal pages; for a hot fix on `llms.txt`, purge that exact URL. |
| **The browser tab** | Whatever was loaded before | Reload | A screenshot of a tab opened before the deploy looks exactly like a failed deploy. |

## The one habit that saves time

Check with a URL that **no cache has seen**: add a unique `?nocache=<timestamp>`. Pages with query
parameters skip the page cache, and the CDN key changes. If that copy is right, the code is right,
and the problem is a cache. If that copy is wrong, stop purging and read the code.

## And one we learned last

Our CDN shows a bot challenge for search URLs with query parameters, and a headless check from outside
cannot pass it. To verify those pages, we request them **from the server itself, pinned to the origin
address**: same TLS name, no CDN in the way.

**Takeaway:** write your cache layers down in the order a request meets them, with the purge command
next to each. "Clear the cache" is five different operations.
