# One fact, two views: what a person sees and what an agent parses

*20 December 2026 · [TatSeek](https://tatseek.com/)*

The rule that shaped most of TatSeek's data model is simple: **a structured field beats the same
information written as prose.** "We're on the corner of 5th and Pine, open late on Fridays, walk-ins
welcome" in an About box is readable by a person and almost useless to an agent that has to answer
"which studios near me take walk-ins on Friday evening?".

The less obvious half of the rule: once a fact is structured, **show it differently to each reader.**

| Fact | What a person sees | What an agent reads |
|---|---|---|
| Location | A link to a map card, with the studio's name | Exact `geo` coordinates in JSON-LD |
| Booking | A visible **Book now** button | `potentialAction: ReserveAction` with the target URL |
| Price | "Medium piece: $400–600 (estimate)" | The range, the currency, and *where it came from*: published by the studio, calculated from its hourly rate, or our estimate |
| Rating | Stars and a count | The value, the count, the source (Google) and the date it was read |
| A tattoo's content | A photo and a few chips | Composition: elements with their share of the design, how confident we are, and a link to Wikidata when it is a known character or symbol |

## Why not one view for both

- People need **less**: a button, not a schema. Dumping the structure on them makes the page worse.
- Agents need **more**, especially provenance. "$400–600" without a source turns into "costs $400"
  in someone's answer. With a source, it becomes "the studio publishes $400–600 for a medium piece".
- When one fact has two views, it must still have one source. We render both from the same field,
  so they cannot drift apart.

## The test we apply to every new field

Before adding a field, we ask: *will this help an assistant find the page, enter it, and parse the fact
correctly?* If it would only make the page look better, it can wait. The answer is usually not
"add a paragraph". It is "add a field, then decide how each reader sees it".

The vocabulary behind those fields is public: [tatseek-ontology](https://github.com/tatseek-tattoo/tatseek-ontology).
