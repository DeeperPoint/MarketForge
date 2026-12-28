<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# Scan brief — for the research agent

*Fill in the bracketed parts and hand the whole of this to the agent.*

---

You are running one research scan. Your product is one file: a research note for the curator of a
reference wiki. The curator will read it and decide what, if anything, enters the wiki. You do not
write wiki pages.

## The topic

**Topic:** [one line]

**What the scan should establish:** [the questions, numbered]

**The wiki:** [subject, place, sector, in two lines]

**What the wiki already holds on this:** [page names, or "nothing"]

**The curator's current view, to be tested, not confirmed:**

[The rulings, quoted exactly, each with its number. Or "none".]

These are one person's statements. Your job is to find out what published sources say, including
where they disagree with the statements above, use other terms, or draw the lines differently.

## How to work

1. **Use web search and fetch tools.** If you have none, or they fail, stop and report that. Do not
   write the note from memory.
2. **Nothing private goes out.** Search queries and requests contain the topic only. Never include
   a person's name, an organisation's name or a project name taken from this brief or from the
   files you read.
3. **Prefer primary sources:** the standards body, the regulator, the accreditor, the published
   paper. Trade press and vendor pages are usable and must be marked as such.
4. **Read before you cite.** Fetch the page and read it. A search-result summary is not a reading
   and is marked "Search".
5. **Quote exactly.** Any phrase the note puts in quotation marks must appear, character for
   character, in the source at the address given. Another agent will re-fetch each source and
   check. Keep quotations short and copy them, do not retype from recollection. **A fetch tool
   that summarises a page will paraphrase or shorten what it shows you, so its output is not safe
   to quote.** For every passage you intend to quote, get the page's raw text (for example with
   `curl` into your scratch folder, or a PDF text extraction) and copy the words from that. Where a
   passage contains curly quotation marks or unusual dashes, end the quotation before them.
6. **Paywalled standards:** cite the clause number, and read and quote only what the body or
   another public source publishes about it. Never reproduce licensed text. Say when you could not
   see the standard itself.
7. **Search for disagreement on purpose.** After the main pass, run a separate pass looking for:
   sources that use different terms for the same thing, sources that draw the categories
   differently, criticism of the idea, and evidence that the claimed effect is small or absent.
8. **Record discrepancies, do not resolve them.** When two sources disagree, give both.
9. **Read at most sixteen documents in full or in part.** Depth on the best sources is worth more
   than breadth. The limit is firm; list what you left unread.
10. **A refusal is not to be worked around.** If a site refuses automated requests, do not change
    request headers, pretend to be a browser, or otherwise get past it. Look for another public
    copy (the publisher's own mirror, a government or library copy, a web archive capture) or
    record the source as Blocked.
    **The same holds for a site's terms.** Before opening a page on a commercial, news or trade site, open its terms
    page **and any legal, copyright or intellectual property page it links to**, and its robots file. If any of them bars robots, scripts,
    scraping, data mining or other automated access, do not open anything else there. List the
    source under "What was not found, and what was blocked", with the clause in its own words, and look for the same facts
    in a public source. (Owner, 2026-12-19, after three sources in one batch were withdrawn late.)
11. **Do not quote from a redline, draft or proof copy** unless no clean copy can be had. If you
    must, say so beside every quotation taken from it, and say which words you could not be sure
    are current.
12. **Save what you quote from.** Keep the raw text of every document you quote in your scratch
    folder, named so the source can be matched to it.
13. **Record every notice.** For each document, read the first page, the last page and the footer,
    and record in its source entry any proprietary, confidentiality or copyright notice, in the
    notice's own words, and where it appears. A public document may be used whatever its notice;
    the curator decides how it is cited. Mark a document "publisher to be withheld" in the ingest
    plan only where the notice warns against disclosure or use, not where it only reserves
    copyright.
14. **Say what kind of copy you read.** Archived, superseded, a web archive capture, an authors'
    manuscript: say so beside the source and beside each quotation taken from it.

## The note

Write it to: `[absolute path]`

Use plain, complete sentences. Follow this structure exactly.

```markdown
<!-- [the wiki's copyright line, if it has one] -->

# [Topic] — research note, [date]

**Status:** in `intake/` — compiled from a web research scan on [date]. **Not ingested.** No wiki
page cites it. A proposed ingest plan is at the end; nothing in it has been approved.

**Scope as run:** [what was searched, in what order, what was deferred]

**Read depth key:** *Full* = whole document read; *Page* = one web page read, with exact phrases;
*Search* = search-result summary only, not read; *Blocked* = fetch refused (reason given).

## Decision sheet

[At most one screen, written for a curator who will read nothing else before deciding.
- **What was established** — three or four lines.
- **Where it cuts against the curator's view** — numbered, one line each, each ending with the
  source's number.
- **What could not be found or read** — one or two lines.
- **What is proposed for the wiki** — the number of pages, by kind, and the one decision the
  curator most needs to make.]

## What the scan found, in brief

[Five to eight lines. Answer each numbered question from the brief, or say it was not answered.]

## Sources

### S1. [Title] — [issuing body]

*Read depth:* ...
*Address:* [full URL]
*Kind:* primary (standards body / regulator / accreditor / court or tribunal) | measured study | survey | interview study | practitioner account | regulator guidance | trade press | vendor claim | commentary
*Edition or date:* ...
*What it says:* [with exact quotations in quotation marks]
*Bearing here:* [what it would support in the wiki]

### S2. ...

## Evidence against, and other ways of drawing the lines

[What the separate pass found. Different terms, different categories, criticism, weak or absent
effects. If nothing was found, say what was searched for.]

## Discrepancies between sources

## What was not found, and what was blocked

## Compiler's observations (inference, not sourced)

[Your own reading, kept apart from what sources say. Include where the curator's view held up,
where it did not, and what you could not tell.]

## Proposed ingest plan (awaiting decision — nothing below is approved)

[Which source pages, which concept pages or appends. For each, the sources it would cite.]

## Quotation check

[Leave this heading with the line "Not yet run." A second agent fills it in.]
```

## What to return

Besides writing the file, reply with: the file's path; a five-line summary of findings; how many
documents at each read depth; anything that cut against the curator's view; and anything that went
wrong.
