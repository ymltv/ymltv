# It wasn't the bots: a cache that failed softly

*13 January 2027 · [TatSeek](https://tatseek.com/)*

On 17 December our site answered "429 Too Many Requests" to every visitor for almost seven hours. We had been
here before: a week earlier, a crawler walking every filter combination had taken the site down, so the first
suspect was obvious. In the server log there was a bot too, a new one, sending two filters instead of three, just
under our blocking rule.

It still wasn't the cause.

## The number that cleared the bots

Cloudflare reports, hour by hour, how many requests it passed to the server instead of answering from its own
cache. That day it was **2,500–5,500 an hour. The day before it was 4,000–6,000, and nothing broke.** The server's
load average was 0.2. Whatever was filling the account's PHP process limit, it was not more traffic.

## The cause

The PHP error log had one line repeated about 500 times an hour since 07:52 UTC: the Redis socket refused us
with "Permission denied". The hosting provider had restarted its shared Redis, and our account lost access.

WordPress did not crash, and that was the problem. The object-cache drop-in is set to fail "gracefully": the site
keeps running, but it caches nothing. Every request recomputed every list of similar photos, every count and
every statistic. Requests took longer, held their PHP slots longer, and the fixed process limit filled up. A bot
then makes it worse, but even ordinary traffic would have been enough.

Re-reading the logs, our "bot outage" of 9 December had started at **07:52:17 UTC**, with the same Redis error.

## What we changed

- **A circuit breaker in `wp-config.php`.** On the first cache error, write a flag file. While it exists,
  WordPress starts with the object cache off, and transients go to the database, where they are at least reused.
  Once a minute one request checks the socket. When the socket answers, the flag goes and the cache is flushed
  once. While the cache is healthy, nothing is checked at all.
- **A new first question in an outage:** did traffic to the server actually grow? If not, look inside before
  writing another firewall rule.
- The two-parameter bot got its rule anyway. It came from one country where the site has no audience, so we
  blocked that pattern for browser user agents only. Named agents from there are still served.

The code and the numbers are in
[BOT-DEFENSE.md](https://github.com/tatseek-tattoo/agent-ready-website/blob/main/BOT-DEFENSE.md#when-it-isnt-the-bots-a-cache-that-fails-softly).
