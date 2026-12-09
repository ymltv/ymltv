# Search statistics that bots can't drown

*24 December 2026 · [TatSeek](https://tatseek.com/)*

TatSeek shows its own search log on a public page, [tatseek.com/stats](https://tatseek.com/stats/):
top queries, queries that found nothing, queries we had to relax. It is the cheapest product research
we have, and it was being written mostly by bots.

## Two kinds of noise

**1. One query, repeated thousands of times.** A script repeated one filter label about 20,000 times
in a few days. Ranked by raw count, it filled the whole "top searches" table.

*Fix:* a query counts **at most once per hour**. A person who searches "fine line forearm" three times
in a minute is still one interest. A script that repeats it all day becomes 24 at most, not 20,000.

**2. Combinations nobody would type.** After the first fix, the top was still odd: "walk ins welcome"
+ Japanese + design + a city, and so on. Looking at the last 30 days of the log:

| Filters in one search | Rows |
|---|---|
| 0–1 | ≈ 6,000 |
| 3 | ≈ 25,000 |
| 5 | ≈ 120,000 |

About **97 % of rows had three or more filters at once**, random combinations walked by a crawler.
People search with words and at most a filter or two.

*Fix:* the statistics now leave out searches with 3+ filters. The search itself still accepts them
(a person *can* build one with the filter panel). They are just not counted as demand.

## What the table looks like now

Real queries reached the top: "new school", "walk-ins", "fine line", "neo traditional", and a
handful of words people actually type. Some crawler residue is still visible, and that is fine: it is
a long tail now, not the headline.

## The "no results" list

"No results" queries are the most valuable part. They tell us which styles, cities and subjects
people look for that the catalogue does not cover yet. Two rules keep that list honest:
a query appears there only if it never found anything in the last 30 days, and only if it was
asked in at least two different hours.

**Takeaway:** before reading your own search analytics, decide what a *person* looks like in the log.
Count that, and leave the rest out.
