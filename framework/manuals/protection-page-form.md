---
title: The Protection Page Form — for Any Wiki That Supports a Matching Marketplace
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: How a market wiki records one outside risk to a deal and how the trade carries it — the fields, the fixed headings, the split between a general wiki and a market wiki, and how a page meets a deal. Second version, revised after three pages from one market; no practitioner has read one yet. Work in progress.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# The protection page form — for any wiki that supports a matching marketplace

**Status: second version, 2026-12-19. Work in progress.** Revised after its first three pages were written from public
sources, on currency, ocean freight and import duty in container sales of one farm export. Nobody from a trade has read a page in
this form yet. Cosolvent cannot yet use these pages to raise questions; see "What is not yet known"
at the end.

## What protection pages are for

Some deals fail after the match is made. Both sides agree on fit and price, and then neither will
commit, because something outside the deal may move before it is carried out: an exchange rate, a
freight rate, a tariff, a rule, the value of a machine. Each trade has customs for carrying such a
risk. People inside the trade know them. A newcomer, or a small participant dealing with a stranger,
often does not.

A protection page records one such risk and how the trade handles it. It does two jobs:

1. **It lets the marketplace raise the question.** While two parties assemble a deal, the
   marketplace can ask what will happen if the figure moves, and cite the page.
2. **It gives both parties the same starting point:** who usually carries the risk, what happens if
   they agree nothing, which protections exist, and what sizes are customary.

A route records a way through a requirement. A protection page records a way to carry a risk. The
two are kept apart because they answer different questions: whether a pair may deal at all, and
whether a pair that may deal will dare to.

## What belongs on a page, and what does not

**The wiki holds what is true of the trade whether or not a deal exists.**

| Belongs on the page | Does not |
|---|---|
| Who carries the risk by custom | What these two parties agreed. That is the deal's |
| What happens if the contract says nothing | Legal advice on one contract |
| The protections that exist, which of them the trade is known to use, and what each needs | A recommendation to use one |
| Which published figure the trade accepts as a reference, and where it is read | Today's value of that figure |
| Customary sizes, with their sources | The sponsor's own default for this marketplace. That is a setting |
| How far the figure has moved in the past, with dates | A forecast |
| Which kinds of provider serve small participants, and on what minimum | An endorsement of one provider |

A figure that changes from week to week stays out, because a twin or an installation reads one
recorded version of the wiki and the figure would be stale. The page says where it is read and
holds its history up to a stated date.

## Where a general wiki exists: two wikis, one page

Added 2026-12-19, when the first pair of wikis was stood up for this form (a general wiki on a farm sector and a market wiki for one export).

A protection page is a **market wiki** page. It is true of one kind of deal: who carries the risk
there by custom, which protections that trade uses and at what size, the customary bands, the
question to raise. What an instrument or a reference figure *is* belongs in the **general wiki**, on
pages of its ordinary types, and the protection page cites them.

| In the general wiki | On the protection page, in the market wiki |
|---|---|
| What a forward contract or a letter of credit is, what it needs, where it fails a small firm | Which of them this trade uses, and at what deal size |
| A published reference figure, its publisher, its history | That this trade accepts it; the customary band and share measured against it |
| Kinds of provider, and what counts as a regulated service | Which providers will deal with a participant of this market's size |

The test: would a different market in the same field need the same page? If yes, it goes in the
general wiki. A market with no general wiki keeps everything on the protection page.

## The rule that keeps knowledge from becoming advice

A page says that a protection exists and when it is customary. It never says that a party should
adopt one, and it never says what a fair term would be for a particular deal. "In this trade a band
of about 3 percent is customary (source)" is knowledge. "Take a 3 percent band" is advice.

This extends a rule the wikis already keep: a page says a way through exists, never that a person
qualifies.

## The fields

Required fields in the page's frontmatter, each a single choice or a short value, so that a
validator can check them and a program can read them.

| Field | Values | What it is for |
|---|---|---|
| `risk` | A short name, in the trade's words | The heading a participant sees |
| `kind` | currency, input-price, freight, tariff-or-import-rule, regulation, asset-value, performance, other | So that pages can be listed and compared |
| `carried_by` | One of the market's sides, shared, varies, not-established | Who bears it. Use `not-established` until a source or a practitioner says |
| `carried_by_basis` | practitioner, observed-practice, printed-terms, none | What `carried_by` rests on. `none` goes with `not-established` |
| `reference_figure` | The name of the published figure, or `documented` when the evidence is a document the parties exchange | What a term would be measured against |
| `evidence_class` | The wiki's evidence grades | How far the page can be relied on |
| `as_of` | A date | The date to which the history and the customary sizes were checked |

Optional: `reference_source` (where the figure is published), `jurisdiction`, `applies_when` (a
condition a marketplace could evaluate, such as the kind of deal and the facts a deal must state;
its form waits on the engine).

In `wiki.config.yaml`:

```yaml
types:
  protection:
    subdir: protections
    required_fields: [risk, kind, carried_by, carried_by_basis, reference_figure, evidence_class, as_of]
    field_enums:
      carried_by: [seller, buyer, shared, varies, not-established]   # the first two are the market's own sides
      carried_by_basis: [practitioner, observed-practice, printed-terms, none]
```

**The four bases.** *Practitioner:* someone who works in the trade has said so.
*Observed practice:* a survey or a study of what people in the trade do. *Printed terms:* a standard
contract or a trade's rules put it there, which shows what is printed and not how many use it.
*None:* nobody has said.

## The sections, in this order

The headings are fixed, so that a program can find each part without a language model.

| Heading | What goes under it |
|---|---|
| **The risk** | What can move, between which two moments, and who is hurt. Two or three sentences. Name any neighbouring risk the page leaves out |
| **When it binds** | The kinds of deal in which it matters, and the kinds in which it does not |
| **Who carries it by custom** | With a source, and what kind of source it is. Where nothing is known, say so and give what printed terms show |
| **If the contract is silent** | What follows if the two parties agree nothing about this risk: the trade's standard terms, the law that governs them, and any rule that applies whether or not the parties choose it |
| **What protections exist** | Each in a short paragraph: a clause in the sale, an instrument from a provider, a practice. Say which of them this trade is known to use, if any |
| **What each protection needs, and where it stops working** | One entry for each protection above, in the same order: what it needs (a credit line, a reference both sides accept, a counterparty willing to sign), then the point at which it fails a small or new participant |
| **Reference figure, and where it is read** | The figure, its publisher, when it is published |
| **Customary sizes** | Bands, shares and limits the trade uses, each with a source |
| **History** | How far the figure has moved over the usual length of a deal, year by year, to the `as_of` date |
| **Question to raise in deal assembly** | One question, worded for both sides, that asks what will happen and proposes nothing |
| **Providers** | The kinds of provider, and named ones where a source lists them, with minimum terms |
| **Sources** | Every statement above cited |

**The question is the part a marketplace shows word for word.** Write it so that it can be put to
either side unchanged. "The price is in US dollars and shipment is seven months away. What happens
if the exchange rate moves?" does this. "Would you like to add a currency clause?" proposes a
remedy and should be reworded.

## How a page meets a deal

A term the parties agree is recorded in the deal, in the same eight fields for every risk. The page
supplies a starting point for some of them and the parties supply the rest.

| Field of an agreed term | Where its starting value comes from |
|---|---|
| Risk named | The page's `risk` |
| Reference | "Reference figure, and where it is read" |
| Base value | The deal: the figure on the day of agreement |
| Band with no adjustment | "Customary sizes" |
| Sharing rule outside the band | "Customary sizes" |
| Limit and exit | "Customary sizes" |
| Reading date | The deal |
| Who reads it | The deal |

The parties may change any value or decline the term. A declined term is recorded as declined.

## Writing one

1. **Find the risks that bind.** Ask the sponsor which outside movements have killed deals that
   were otherwise agreed. A market may have none, and then it has no protection pages.
2. **One page per risk.** A currency page and a freight page, never one page on "export risks".
3. **Research it as a scan.** One topic in, one intake note out, every quotation checked.
4. **Get the custom from someone in the trade.** Expect "Who carries it by custom" and "Customary
   sizes" to be empty after the scans. On the first three pages, public documents filled the second
   on none and the first on one, from printed contracts. A practitioner is the source for those two
   sections and not only a check on them. Until there is one, the page says `not-established` and
   still raises its question.
5. **Check the question against the rule above.**
6. **Write the page on what counts as a regulated service** before any marketplace offers to do
   more than record a term. Holding money, setting a rate and arranging cover are licensed
   activities in most places, and the sponsor needs to know where the line is.

## What is not yet known

- **Whether the form holds in another market.** Its three pages are all from one, and no
  practitioner has tried them.
- **What `evidence_class` should say for a page like these.** The wikis' grades have no value that fits
  a page resting on contract forms, statutes and official data together. All three say `commentary`.
- **Whether `as_of` needs splitting.** It now stands for two dates, the end of the history and the
  day the sources were checked.
- **Where to put a risk that stays with the other side whatever the contract says,** such as a buyer
  who walks away from a new duty. The duty page has it under "The risk".
- **Whether it fits a risk that is not a number read on a day,** such as a certificate being
  withdrawn.
- **Whether participants will accept terms raised this way.** Only people in a trade can say.
- **How a marketplace uses the page.** On 2026-12-19 Cosolvent quoted reference library text in its
  stories and briefs and raised no questions from it. A design for that exists and nothing is
  built. Until it is, a page is read by people and by the question page (Ask), and a market can
  name a risk term among the fields a deal must fill.
- **How the page reaches the engine.** CommonContext's wiki export knows a fixed list of page types
  and would pass this one as unclassified text.
