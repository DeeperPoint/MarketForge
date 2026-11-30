---
title: The Story Form — for Any Wiki That Supports a Matching Marketplace
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-11-29'
summary: How a wiki that supports a matching marketplace writes its stories, real or constructed — the seven fields that say whether a story happened and how it may be used, the page's label and sections, and how a marketplace may use a story safely. First version, from one wiki; work in progress.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# The story form — for any wiki that supports a matching marketplace

**Status: first version, 2026-11-28. Work in progress.** Designed from three stories in one wiki,
a general wiki on precision manufacturing, and adopted there the same day. It will be revised as
more stories are written (after ten at the latest), so expect it to change. Whether stories written
this way improve a marketplace's match stories has not been tested; see "What is not yet known" at
the end.

## What stories are for

A story is an account of a deal, a failure or a market, real or constructed. In a wiki that
supports matching, stories do three jobs:

1. **They show that something is possible.** A participant who doubts a route exists is shown a
   case where someone took it.
2. **They carry what no rule records:** who hesitated, over what, and what met the hesitation.
3. **They give a marketplace a pattern** for the match story it writes when it proposes a deal: the
   likely objection in a situation of this kind, and the kind of answer that has worked.

A wiki's first purpose is to support the marketplace and its matching. It has other uses as well,
such as answering a reader's questions directly, and a story can serve those too: to explain a
requirement by example, to show a newcomer how a deal of this kind unfolds, to let a sponsor see
what a market could do before it exists.

Only a real story can do the first job as evidence. A constructed story can do the second and third
when no real case is available, which in a thin market is most of the time. It is never evidence.

## The rule that makes constructed stories safe

Every story says, in a field and in words at the top of the page, whether it happened. A story whose
`reality` is anything other than `real` (composite, imagined or speculative, or one with no value) is
never cited as evidence for a claim on another page, and a marketplace never presents one to a
participant as a precedent. It may be used as an illustration, labelled, or as a
pattern for how an argument is built.

## The fields

Seven required fields, each a single choice, so a validator can check them and a program can filter
on them.

| Field | Values | What it is for |
|---|---|---|
| `reality` | real, composite, imagined, speculative | Whether it happened. A composite joins elements of real cases; an imagined case did not happen; a speculative one is about what might |
| `origin` | published, told-to-the-wiki, constructed | Where the story came from, kept apart from whether it happened. A published scenario is published and imagined at once |
| `evidence_class` | the wiki's evidence grades, plus `illustration` | How far it can be relied on. `illustration` means it is not evidence |
| `viewpoint` | supplier, buyer, facilitator, market-maker | Whose story it is, so a reader can be shown one from their own side. Rename the first two to the market's own sides |
| `outcome` | worked, failed, changed-course, unresolved | How it ended |
| `named_parties` | public-record, consented, anonymised, no-one, invented-people-real-institutions | Whether anyone identifiable appears, and on what basis. The last value is for a constructed story whose characters are invented but which names real bodies and gives them invented roles; the page says so |
| `subjects` | wiki pages, at least one | What the story illustrates: a requirement, a worry, a task. A story that illustrates nothing does not belong |

Optional: `publication`, `published_date` and `url`, expected when the origin is published;
`themes`; `jurisdiction`.

In `wiki.config.yaml`:

```yaml
types:
  story:
    subdir: stories
    required_fields: [reality, origin, evidence_class, viewpoint, outcome, named_parties, subjects]
    field_enums:
      reality: [real, composite, imagined, speculative]
      origin: [published, told-to-the-wiki, constructed]
      evidence_class: [<the wiki's grades>, illustration]
      viewpoint: [supplier, buyer, facilitator, market-maker]
      outcome: [worked, failed, changed-course, unresolved]
      named_parties: [public-record, consented, anonymised, no-one, invented-people-real-institutions]
```

## The page

**The label,** a blockquote directly under the title, in fixed words:

| `reality` | The label says |
|---|---|
| real | "A real case, from [published accounts / the company's own account / the wiki's sponsor]. [Checked against … / Not checked against any record.]" |
| composite | "A composite. Each element comes from a real case; the combination is constructed." |
| imagined | "An imagined case. It did not happen. It is built to show [what]; the facts it relies on have not been checked by this wiki except where a citation says so." |
| speculative | "A speculative case about how [a market, a rule] might work. It has not happened." |

**The sections,** in this order:

1. **What happened.** The account, in order, with its sources.
2. **What it shows.** A few points, each one thing the case demonstrates and no more.
3. **Where it bears.** Links to the requirement, worry or task pages it illustrates, and what it
   does not establish.
4. **The objection and what answered it.** Two or three lines: the hesitation one party had, and
   what met it. Written to stand apart from the story's particulars, because this is the part a
   marketplace reuses as a pattern.
5. **What is not known** (a real or composite story) or **What is assumed** (an imagined or
   speculative one).
6. **Sources,** when there are several.

## How a marketplace would use it

A match story has to "surface and answer the single most likely objection" (the travel test in the
Content Match Story guideline). The composer that writes it has the deal's facts and some market
context; it has nothing that tells it which objection is likely in a situation of this kind. The
stories, with the wiki's pages on what participants worry about, are that source.

The safe way to use a story for this is as a pattern, not as text:

- Choose stories by `viewpoint`, by `subjects` (the requirement or worry in play) and by `outcome`.
- Pass the composer the section "The objection and what answered it", not the narrative. That keeps
  an invented shop, figure or place from leaking into a real participant's match story.
- A real story may also be cited to the participant, with its label. A constructed one may not.

## Other uses, and the guardrail for each

| Use | What a constructed story may do | The guardrail |
|---|---|---|
| Answering a reader's question | Illustrate an answer | The answer shows the story's label beside it, and no factual claim in the answer rests on the story |
| Explaining a requirement or a market to a newcomer | Show how a case of this kind unfolds | The label stays at the top; the facts the story relies on are cited to real sources |
| Showing a sponsor what a market could do | Describe a deal that has not happened | Marked speculative; never mixed into a list of real cases |
| A marketplace's match story | Supply the pattern of objection and answer | Only that pattern is passed on, never the narrative |

In every use, a program that selects stories can filter on `reality`, so a constructed story is
never returned where evidence was asked for.

## Where the wiki's duty ends

The wiki holds constructed stories with the label and the fields that let a tool control their use.
Which tools use them, and how, is each tool's own design decision; a tool not yet built may use
them more actively than any does now. Holding them does no harm so long as their use is controlled,
and the control is the `reality` field and the label. (Owner's ruling, 2026-11-28, R27 in the
rulings log of the wiki the form was designed in.)

## What is not yet known

- **Whether it works.** No one has compared match stories written with and without such a pattern.
  The test is small: a handful of synthetic deals from a twin, each written both ways, judged by
  the sponsor.
- **Whether the wiring exists.** In the shared marketplace engine the match story composer has no
  input for patterns today. Using stories this way is a change there, to be agreed with its
  developer, along with how the shared retrieval rules treat the `reality` field.
- **How many constructed stories are worth writing.** Proposed rule: write one only to fill a gap,
  where no real story covers a worry or a viewpoint that matters to a market's deals.
