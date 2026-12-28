---
title: Knowledge Organization Manual
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: Where the knowledge behind a matching marketplace lives (general wikis, layers,
  market wikis, profiles, requests, vocabulary, the operational record), what each
  place is for, what may flow between them, and how each is built. A framework, revised
  as markets are built; each section carries its state. Work in progress.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Knowledge Organization Manual

> **Work in progress.** This manual is a draft. It is being tried on real builds and will be
> updated as the details are settled, so expect it to change. Each section says how far it has got.
> Where it failed you, say so in an issue on this repository.

A matching marketplace draws on knowledge held in several places: what is true of an industry,
what changes for one group, what is true of one kind of deal, what one party is and wants. This
manual names those places, says what each is for and what it must not hold, sets the rules for
deciding where an item goes and what may move between places, and points to how each is built.

It is a framework, written before every part of it has been tried. It is meant to be revised as
markets are built, and every revision is recorded (section 10).

> ### State of each section
>
> | State | Meaning |
> |---|---|
> | **Ruled** | The owner has ruled; the ruling is cited |
> | **In use** | Built and used in at least one wiki or twin; named |
> | **Proposed** | Written here, not yet ruled on or tried |
> | **Open** | A question this manual cannot yet answer |
>
> A section's state is the state of its weakest claim. Where one line differs, it says so.

**Where this sits.** The [build recipe](wiki-to-twin-recipe.md) says how to build a twin's wiki
step by step; the [sponsor wiki guide](sponsor-wiki-guide.md) says what a sponsor must supply; the
[wiki engine](../../plugins/deeperpoint-wiki/README.md) does the charter interview, the research
scans, the ingest, lint and query. This manual sits above them: it says which place a piece of
knowledge belongs in, so that each of them is pointed at the right place. It does not restate them.

**Citations.** Rulings cited as R*n* are the owner's rulings in the rulings log of the general
manufacturing wiki, the second worked example; that wiki is a private repository, so the rulings
this manual rests on are described here rather than linked. Rulings made on this manual itself are
cited as "log, v*n*": they are recorded, in the owner's words, in a revision log the maintainers
keep.

---

## 1. Two axes — Ruled (log, v2)

The places differ along two axes, not one.

- **Specificity.** From what is true whoever is trading, through what is true of one kind of deal,
  to what is true of one party, to what is true of one deal.
- **Voice.** Whose knowledge it is, and who must review it before it is relied on. Most knowledge
  is reviewed by the wiki's owner. Some is the knowledge of a group, and only members of that group
  may confirm it.

A layer (place 2) is set apart by voice. The other places are set apart by specificity. A layer
could in principle exist at any level of specificity.

## 2. The places

Which places there are is ruled: the owner's four (places 1 to 4), with the request and the deal
split from the profile (place 5), and structure and the operational record added (places 6 and 7)
(log, v2). What each place holds is described below at its own state.

### Place 1 — The general topic wiki — In use; scope Ruled

**Holds** what is true of an industry or a field whoever is trading, and serves several markets.
Standards and regulations and what each is for; kinds of requirement and where an alternative can
come from; certificates and accreditations; costs of activity common to the whole field, such as
certification to a standard (R50); real cases of general interest; constructed stories, labelled
(R25 to R27); standing documents published by parties, as starting positions (R41).

**Does not hold** one party's instructions for its deals (R37); one order's requirements (R38);
hourly rates and machine costs (R50); anything true of only one kind of deal.

**Governed by** the wiki's owner and reviewers the owner authorises (R43). Open by default at twin
grade, with pages marked not for sharing held back (R44, R45).

**Examples.** A general wiki on precision manufacturing (R19, R20) and one on workplace cultures
(practical and social cultural distance at work). Both are private repositories.

**Built with** the wiki engine's sponsor interview (`/deeperpoint-wiki:charter`), research scans
(`/deeperpoint-wiki:scan`), ingest and lint; recipe stages 0 to 6.

### Place 2 — A layer within a general wiki — In use (one wiki)

**Holds** what changes for one group. The workplace-cultures wiki's configuration defines it as
"what changes in a scenario, or a set of scenarios, for one group; needs review by members of that
group".

**Governed by** members of that group. A layer page carries the group, a review status and the
reviewer by role, never by name, and stays marked as needing review until a member of the group
has checked it or every group-specific claim is cited to a public source.

**Example.** A layer for one group of workers in the workplace-cultures wiki.

**Open.** Whether a market wiki may have layers of its own; whether the manufacturing wiki needs
any.

### Place 3 — A market wiki inside a twin — Proposed; one charter drafted

**Holds** what is true of one kind of deal only: how it is contracted, priced and insured, and who
carries which risk; that market's rates and ranges as dated tables; that market's stories; the
record that a way round answers one of that market's gates, while the document that grants the way
round stays in place 1 (split by specificity, 2026-11-26; R47, point 2). In manufacturing, the costs
ruled out of place 1 belong here, if held at all: hourly rates, machine costs, set-up and first
article cost, inspection fees, freight and rigging (R50, R51).

**Also holds** the pages that guide generation of the market's synthetic population (page types
`vocabulary`, `rule`, `exemplar`, `axis`), because they are keyed to this market's profile fields
(ruled; log, v4). Definitions of the terms stay in place 1 and are cited. Not built: the wiki engine
does not define the four types, and no wiki has a page of them.

**Governed by** the market's sponsor.

**Example.** The companion wiki inside the capacity-exchange twin (a private repository), which
pins the manufacturing wiki in its provenance file. Its charter is drafted; it holds no pages yet.

### Place 4 — The participant profile — place Ruled (log, v2); content Proposed

**Holds** what stands across one party's deals: what it can do, what it holds (certificates,
registrations, equipment), what it wants, and the standing terms it trades on.

**Governed by** the participant. In a twin the participants are a synthetic population
([the index of the suite](../../BUILDING-A-TWIN.md), stage 8), and the population's builder stands
in for them.

**Read by** the matching engine.

### Place 5 — The request and the deal — place Ruled (log, v2); content Proposed

**Holds** what is specific to one deal: one order's requirements; a party's own instructions for it,
which the matching engine asks for before it explores matches (R37); and the facts both parties have
agreed, which Cosolvent's story composer calls "the party-agreed snapshot".

**Why it is separate from the profile.** It lives as long as one deal, it is more confidential, and
the other party sees parts of it during a match. A purchase order already has both parts: "specific
order requirements and general terms and conditions" (R38). The first belongs here, the second in
the profile.

### Place 6 — Structure: vocabulary, descriptor, gates — place Ruled (log, v2); In use (one twin)

**Holds** not knowledge but the terms knowledge is expressed in: the controlled vocabulary a profile
must use to be matched, the market's descriptor (`topic_descriptor.yaml`), and its gates and tasks.

**Comes from** place 1 and place 3. The manufacturing wiki's configuration carries a vocabulary hook
that feeds a controlled vocabulary to the capacity exchange; most of the exchange's vocabulary values
trace to a page in that wiki (its charter, section 3).

### Place 7 — The operational record — place Ruled (log, v2); content Open

**Holds** what a marketplace learns by running: which matches were proposed, taken up or refused,
and why where known. Synthetic in a twin. In production, the most sensitive place, and a production
sponsor's to govern: "If a sponsor assumed ownership as a production site, they would set the rules"
(R44).

### Outside by design — Ruled for one wiki

Some knowledge is restricted by those who hold it and is kept out of every place, even where it is
public. Sacred or ceremonial knowledge that a community passes on in its own way, on its own terms,
is the standing case: nothing flows from it into any wiki or twin. A framework must say what is excluded as well as what is
included.

## 3. Deciding where an item goes — Proposed

Ask in this order; stop at the first yes.

1. Do those who hold it restrict it? **Outside.**
2. Is it about one deal? **Place 5.**
3. Is it about one party, standing across its deals? **Place 4.**
4. Is it a term the matcher must recognise? **Place 6**, derived from the page that defines it.
5. Is it true of one kind of deal only? **Place 3.**
6. Does it change for one group, and need that group's review? **Place 2.**
7. Otherwise: **place 1**, if it falls inside that wiki's scope and its scan topic was approved
   (R42).

Cases already ruled, as tests of the sequence:

| Item | Place | Ruling |
|---|---|---|
| Cost and time of certification to a standard | 1 | R50, R51 |
| Hourly rates, machine costs, set-up and first article cost, inspection fees | 3, if held at all | R50, R51 |
| A party's general terms, quality manual, clause library | 1 as a starting position, when public; 4 as that party's own terms | R38, R41 |
| One order's requirements; a party's instructions for one deal | 5 | R37, R38 |
| First article inspection, as a practice | 1; whether one customer requires it is 5 | R36 |
| The document that grants a way round | 1 | R47, point 2 |
| The record that a way round answers a market's gate | 3 | R47, point 2 |
| A public document with a proprietary warning | 1, publisher withheld | R39 |
| How a trade carries an outside risk: who bears it by custom, the usual protections, customary sizes, the accepted reference figure and its history | 1, or 3 if true of one kind of deal only, as a protection page | Owner, 2026-12-19 |
| The term two parties agree against such a risk, or their decision to decline one | 5 | Owner, 2026-12-19 |
| Today's value of a rate; the duty in force this morning | No place. A market's own service reads it live; the wiki holds where it is read and its history | Owner, 2026-12-19 |
| The sponsor's default for a band or a limit in this marketplace | A setting, with the sponsor's rulings. It is a choice, and no page states it as a fact of the trade | Owner, 2026-12-19 |

## 4. What may flow between places — Proposed

- **Down, freely.** Place 1 to place 3 by pinning and citing; place 1 and place 3 to place 6;
  place 6 to place 4, as the terms a profile is written in.
- **Up, only with consent.** Nothing moves from a profile, a request or the operational record into
  a wiki without the party's agreement. What a party tells a wiki is anonymised unless it agrees
  (R43).
- **Sideways, by promotion.** An item in a market wiki that proves true of other markets is promoted
  to the general wiki, and the market wiki keeps a link. No promotion has been done yet.
- **Out, by selection.** A twin loads a selection of a general wiki, not the whole of it
  (the manufacturing wiki's charter, section 7); a public share site carries only pages marked for
  sharing (the workplace-cultures wiki's share export). These are views of a place, not places.
- **Never** from outside-by-design material into any place.

**Open.** What may flow from the operational record back into a market wiki as evidence, and in what
form.

## 5. Who reads which place — In use, as of 2026-11-29

| Reader | Reads | Does not read |
|---|---|---|
| The matching engine (Cosolvent) | Profiles and requests (4, 5), in the terms of 6 | Any wiki |
| The match story composer | "Deal-specific facts (the party-agreed snapshot)" and "confirmed market conditions (curated reference-library context)"; speculative signals are excluded (`Cosolvent/backend/app/modules/deals/composer.py`) | Nothing by label: its market context is a search of the whole reference library (checked 2026-11-30, `Cosolvent/backend/app/modules/deals/service.py` at `b5d1c79`) |
| Ask, on a wiki | That wiki (1 or 3) | Profiles |
| A twin's builder | Everything, labelled | Outside-by-design material |

Checked 2026-11-30: the retrieval changes of 2026-11-24 leave chunks labelled `demo_invented` or
`generation` out of Cosolvent's public `/ask` route only. A wiki engine `story` page is not labelled
that way, so it is not left out, and its `reality` does not travel with it (common metadata guide,
§3.4).

## 6. Labels that travel with an item — In use; one conflict ruled, not built

Every item carries the labels that let a reader decide how far to rely on it, whichever place holds
it. In use in both worked wikis:

- **How good the evidence is:** `evidence_class`.
- **Whether a story happened:** `reality`, `origin`, `named_parties` (the [story form](story-form.md)).
- **What kind of requirement:** `requirement_kind` (R18, R21, R30, R35).
- **Who may see it:** `share`; `publisher_withheld` (R39).
- **Whose voice, and reviewed by whom:** `group`, `review_status`, `reviewer` (layers).
- **Which market it serves:** `markets`.

**Ruled (log, v4); not built.** `evidence_class` means different lists in the wiki engine and in
Cosolvent's retrieval. The lists stay separate. A mapping is applied when pages are loaded into the
engines, and a story's `reality` travels with it. An invented story (a `story` page whose `reality` is anything other than `real`) takes
`demo_invented`;
Cosolvent is then changed to show it as a labelled illustration, never as evidence, within the
guardrails for constructed stories (R27).

## 7. Twin grade and production grade — Ruled for one wiki; general rule Proposed

At twin grade a place may hold unconfirmed items, visibly marked; it is open by default; ways round
stay labelled unconfirmed and no confirmation procedure is set (R39, R44, R45). A production sponsor
sets its own rules for every place it takes over (R44).

**Proposed.** Each place should say which of its rules are twin-grade only. A page standing (unreviewed,
reviewed, confirmed) would let a twin load everything, labelled, and a production site only what has
been raised (proposed 2026-11-26; not ruled on).

## 8. How each place is built — mixed

| Place | How it is built | State |
|---|---|---|
| 1 General wiki | Recipe stages 0 to 6; the engine's charter, scan, ingest and lint skills | In use: stages 0 to 6 run in two wikis, the charter and scan skills in one |
| 2 Layer | The layer page type in the workplace-cultures wiki | In use in one wiki; not written as a method |
| 3 Market wiki | Recipe stage 7 (pin) and a companion charter | Not written; one charter drafted |
| 4 Profiles | [The index of the suite](../../BUILDING-A-TWIN.md), stage 8 (population) | Twin only; production not written |
| 5 Requests and deals | Cosolvent's deal model | Not described here |
| 6 Structure | A wiki's vocabulary hook; the market's descriptor | In use in one twin; not written as a method |
| 7 Operational record | — | Not written |

## 9. Open questions

1. Whether a market wiki may have layers, and whether a general wiki other than the
   workplace-cultures wiki needs them.
2. Whether the composer's market context, today a search of the whole reference library, should come
   from place 1 or place 3.
3. What may flow from the operational record into a market wiki, and in what form.
4. ~~One `evidence_class` list, or a mapping.~~ Ruled: a mapping (section 6; log, v4).
5. When an item is promoted from a market wiki to a general one, and who decides.
6. Whether the page standing of section 7 is adopted.
7. Whether a party's own standing terms, held in its profile, may also be cited by a market wiki.

## 10. How this manual changes

- **Every change is recorded** in a revision log the maintainers keep: the superseded state (a
  commit), the critique or ruling that caused the change in its own words, what was changed, and
  what was considered and rejected. The commit that makes a change says what moved.
- **Every section keeps its state** (the table at the top). A section moves from Proposed to In use
  when a wiki or twin uses it, and to Ruled when the owner rules; the log says which.
- **Rulings stay where they were made.** This manual cites them; it does not restate a ruling as its
  own.
- **It is published while it is still a draft,** so that it can be read and corrected. It will be
  updated as the details are settled; a section's state says how settled it is.
