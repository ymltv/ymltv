# Programmatic pages, but only where the data can carry them

*8 January 2027 · [TatSeek](https://tatseek.com/)*

"Japanese tattoo artists in Seattle" is a real search. So is "realism tattoo artists in Los Angeles".
A catalogue that knows every photo's style, artist and studio city can generate a page for every
style × city pair. Most such pages, on most sites, are thin: three photos and a template sentence.
Search engines learn to ignore them, and people bounce.

In December we launched **City × Style** pages at `/tattoo-artists/{country}/{city}/{style}/`, with
one rule before any code.

## The threshold

A pair gets an **indexable** page only with:

- **≥ 12 photos** in that style from studios in that city,
- by **≥ 3 artists**,
- from **≥ 2 studios**.

Below that, the URL still works for a person who arrives there, but it is `noindex`, and an unknown
style redirects to the city page. Out of all the pairs in the catalogue, 129 passed on launch day.

Why three numbers, not one: 12 photos from a single artist is a portfolio, not a choice. Three artists
from one studio is still one studio's opinion. Two studios is the minimum at which "artists in Seattle"
means something.

## What is on the page

- Artists ranked by **how much of their real, credited work is in that style**, never by payment. Each
  card says why: "26 matching tattoos of 73 in the portfolio".
- A strip of real work from the city in that style.
- Tabs that **stay inside the city**: tattoos, artists, studios in this style, here.
  (The first version reused the global search tabs, and they quietly led people out of the city.)

## How people reach it

Not only through the sitemap. There is a hub page listing every pair, a footer link, and from an
artist's page a "compare with others" link to the pairs that artist belongs to. Agents get the URL
pattern and the threshold in `llms.txt`, so they can build the address instead of guessing.

**Takeaway:** decide the threshold before you generate pages. The threshold is the difference between
a directory and a doorway farm.
