# A tattoo vocabulary where a slug is a promise

*29 December 2026 · [TatSeek](https://tatseek.com/)*

Every tattoo photo on TatSeek is described with a **closed vocabulary**: style, subject, placement,
colour and more, about 290 terms on 19 axes today. It is published as
[tatseek-ontology](https://github.com/tatseek-tattoo/tatseek-ontology) and served live at
`/api/v1/vocabulary`. Three rules keep it usable by people, by our tagging pipeline and by agents.

## 1. A slug is a public contract

`fine-line`, `neo-traditional`, `upper-arm` appear in URLs, API filters and other people's code.
So **slugs are never renamed**. If a name turns out to be wrong, the slug gets an alias, and the old
spelling keeps working forever. If a term should go away, it is deprecated, not deleted.

## 2. An unknown concept is a gap, not a new tag

When the tagger (a person or a model) meets something the vocabulary has no word for, it records a
**gap** instead of inventing a tag on the spot. Gaps are collected, counted and reviewed. A term is
added only when it keeps coming back across several studios. One example: a "one colour" ink type
is waiting until about 40 photos from 3+ studios need it. This is slower, and it is why a
filter means the same thing on every page.

## 3. Words people type are aliases, and aliases can collide

Search maps what people type onto terms: "dainty" → *delicate*, "irezumi" → *Japanese*,
"photoreal" → the top of the realism scale. This month that mapping produced a bug worth describing.

Our photo scan rates realism on a five-step scale: *flat graphic, stylised, **illustrative**,
realistic, photoreal*. The scale's alias list included the plain word "illustrative", and that alias was
registered after the style vocabulary. So a search for "illustrative" quietly meant "realism level:
illustrative" (942 photos) instead of the **Illustrative style** (487 photos). On top of that, the result
chip said "REALISM". It was technically correct and meant nothing to the person searching.

*Fix:* a plain word belongs to the canonical axis, the **style**. The scale keeps only phrases that
cannot be confused ("illustrative look").

**Takeaway:** when two axes share a word, decide which one owns it, and write the decision down where
the next person will look.
