<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# Check brief — for the checking agent

*Fill in the path and hand the whole of this to a second agent, not the one that wrote the note.*

---

You are checking a research note written by someone else. The note is at:

`[absolute path]`

Your one job is to find out whether the note's quotations are really in its sources. You are not
reviewing the note's argument or style.

## How to work

1. Read the note. List every source (S1, S2, …) with its address, and under each, every phrase the
   note puts in quotation marks and attributes to that source.
2. For each source, fetch the address yourself and get its **raw text**: use `curl` (or a PDF text
   extraction) into your scratch folder and search that text. A fetch tool that summarises a page
   paraphrases and shortens, so a quotation missing from its output proves nothing; use such a tool
   only to find your way, never to judge a quotation. If you cannot fetch at all, stop and report
   that. Do not judge quotations from memory. Write your scratch files only in the scratch folder
   you are given, never in the wiki's repository.
3. For each quotation, look for it in the fetched text, word for word. Ignore differences of
   whitespace, line breaks and the style of quotation marks or dashes. Anything else is a
   difference.
4. Classify each quotation:
   - **Confirmed** — found word for word.
   - **Near** — found with a small difference. Give both versions.
   - **Not found** — not in the fetched text. Say whether the idea is there in other words.
   - **Could not check** — the source could not be fetched, or the page shows only part of the
     document. Give the reason.
5. Also note, per source, if the address leads somewhere other than what the note describes, or the
   date or edition the note gives is contradicted by the page.
6. A refusal is not to be worked around. If an address refuses you, do not change request headers
   or pretend to be a browser. Mark those quotations "Could not check", and say whether the
   research agent's saved copy (in its scratch folder, if you are told where) contains them; that
   is recorded as a weaker check, not as confirmation.
   Before fetching a page on a commercial, news or trade site, open its terms page and any copyright page it links to. If they bar robots, data mining, scripts or
   scraping, do not fetch it: report the clause, because the source has to be withdrawn.
7. If a source is a redline, draft or proof copy, say so in the table and mark every quotation
   from it "Confirmed in a redline/draft/proof copy" and not plain "Confirmed".
8. Nothing private goes out: fetch the addresses in the note and nothing else. Do not put names
   from the note into search queries.

## What to write

Replace the content under the note's `## Quotation check` heading, and change nothing else in the
file:

```markdown
## Quotation check

Run [date] by a second agent that re-fetched each source.

**Totals:** quotations N · confirmed N · near N · not found N · could not check N.

| Source | Quotation (first words) | Result | Note |
|---|---|---|---|

**Sources that could not be re-fetched:** ...

**Other problems seen:** ...
```

## What to return

The totals line, and a list of every quotation that is not "Confirmed", with the source and what
you found in its place.
