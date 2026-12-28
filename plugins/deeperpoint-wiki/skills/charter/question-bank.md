<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# Question bank — the sponsor's questions for a wiki that supports a matching marketplace

**Status: draft, revision 2 (2026-11-28). Work in progress,** written from the sittings for one
general manufacturing wiki. Expect it to be cut and reworded as other wikis use it.

The bank is general. A sitting adds questions specific to the wiki, raised by reading its files,
and drops any question the record already answers. Questions are in three kinds; the kind decides
how the question is put, not how much it matters.

**For a general wiki** (one that several markets draw on), read "this market" as "the markets this
wiki serves", and take the notes marked *General wiki*.

---

## K — Only the sponsor knows

No document holds these. They get the conversation. The order is a starting order; follow the
sponsor's thread when one opens.

| ID | Question | What it feeds |
|---|---|---|
| K1 | **A deal that should have happened and did not,** for a reason other than price. What was the stated reason? What was the other side actually worried about? **Fallback, if there is no case to share:** what have you seen stop deals again and again, and is it written down anywhere? | Soft issues; hidden requirements; missing tasks; real stories |
| K2 | **A deal that happened by an unexpected route.** What made it possible? Who proposed the route, and who had to accept it? | Ways round; who the facilitators really are |
| K3 | **What do people in this market worry about that no rule mentions?** Put as numbered proposals to strike, correct and add to. | Soft issues |
| K4 | **How are requirements written in this market, and what is each kind for?** Take two or three common requirements. For each: is it stated as the exact thing to supply, as the outcome needed, or as a process that must be controlled? What is it there to ensure? How else has it been met, and who had to agree? | Ways round; the form of requirement pages |
| K5 | **Which numbers rule a deal in or out?** Which published figures do you trust, which do you know to be wrong, and how fast do they go stale? | Costs |
| K7 | **Which standard contract, model contract or trade rules govern this kind of deal?** Who publishes it, which edition do people use, and which clauses do they change or strike out? **Fallback:** whose purchase order or terms of sale does everyone end up signing? | The first scan; the clause table; protections; the terms a deal must record |
| K6 | **Who else knows this market from the inside** and would talk for half an hour? One from each side if possible. | Referrals; a second view on K1 to K5 |

**What the first sitting taught about K4.** The sponsor's frame, which this question now follows:
the spirit of a requirement is almost never negotiable, but there can be other ways to satisfy it
in full. Requirements come in three kinds, and the kind decides where an alternative can come from.

| Kind | What it states | Where an alternative can come from |
|---|---|---|
| Literal | The exact thing: dimensions, a named material | The specification says so explicitly; or its owner restates it in functional terms; or the supplier proposes an alternative and the buyer reviews and accepts it |
| Functional | The outcome required | Any means that demonstrably delivers the outcome |
| Special process | A process whose outcome cannot reliably be assessed at sale or shipment | Only from who controls and validates the process, never from proving the outcome |

This came from one sponsor in one industry. Treat it as a proposal to put to the next sponsor, not
as settled. Never ask which requirements are "negotiable"; that frame was the interviewer's, and it
was wrong.

---

## D — The sponsor decides

Each is put with the default first. The sponsor accepts, changes or defers it. These usually belong
to a second sitting.

| ID | Decision | Default offered |
|---|---|---|
| D1 | **Scope.** Which sectors or segments does the wiki cover at the start? | The one segment the first market trades in; name the next only when a market needs it |
| D2 | **Place.** Which jurisdictions, and is any other one a comparator or a second home? | One jurisdiction; others as comparators only |
| D3 | **Growth rule.** Does the wiki grow only when a market's task needs a page? *General wiki:* and which markets count as needing? | Yes. A topic with no market behind it waits |
| D4 | **Depth.** How far down does a page go: classes of thing, or individual items? | Classes; an individual item only when a deal turns on it |
| D5 | **Grade.** Is this wiki for a digital twin (testing, teaching, demonstration) or for a production marketplace where real people act on it? | Twin grade. Unconfirmed items are allowed and visibly marked |
| D6 | **Tasks.** Strike, correct or add to the charter's list of what a participant must get done. *General wiki:* not asked; the tasks belong to each market's charter | The drafted list stands as version 1 |
| D7 | **Constructed stories.** May the wiki hold them, and in what words is each labelled where a reader meets it? | Yes; a line at the top of the page saying real, composite, imagined or speculative |
| D8 | **Real parties in stories.** Is a public article enough to name a firm or person, or must they be asked? | A public article is enough for what the article says; anything told in a sitting is anonymised unless the party agrees |
| D9 | **Outside readers.** Will any of the wiki be shown outside, and what is kept back? | Nothing is shared until a page is deliberately marked for sharing |
| D10 | **Review.** Who may mark a page reviewed, and who confirms that a way round is real? | The sponsor marks pages reviewed; a way round is confirmed only by the authority that grants it, in writing |
| D11 | **Stories told by the sponsor.** May a case told in a sitting become a story page, and does the wiki's story form allow a story with no publication behind it? | Yes, labelled "real, as told by the sponsor"; the form is loosened for first-person accounts |
| D12 | **Documents with a notice.** May a public document that carries a proprietary or confidentiality warning be used, and is its publisher named? Does a notice that only reserves copyright change anything? | Use it; withhold the publisher from anything a query returns where the notice warns against disclosure or use; name the publisher where it only reserves copyright. Revisit before a production marketplace |

**Rules that are not offered as choices** at either grade: no invented sources, no invented ways
round, every constructed story labelled, every unconfirmed item marked unconfirmed.

---

## H — Housekeeping

Shown once, at the close of the sitting, with one question: accept all, or change which? A default
is accepted only when the sponsor says so.

| ID | Matter | Default |
|---|---|---|
| H1 | Where the charter and the rulings log live | `CHARTER.md` and `RULINGS.md` beside `wiki.config.yaml` |
| H2 | Where records of ways round live when there are two wikis | The granting document in the general wiki; the record that it answers a gate in the market's wiki |
| H3 | Research habit | One scan, one topic, one intake note; nothing enters the wiki without an approved ingest plan |
| H4 | Size limits | None set. Record the three size numbers at every lint close and set limits when the numbers give a reason |
| H5 | Commits | On a branch; merging is the sponsor's approval |
| H6 | The second sitting | After the first research batch |
| H7 | Who maintains the wiki after it is stood up | The sponsor names a maintainer; the builder's part ends at hand-over |

---

## Changes to this bank

Record each change with its date and the sitting that caused it.

- 2026-12-19: K7 added (the standard contract), on the owner's observation that a contract accounts for most of what affects a deal and is the
  first place to look. Put it early: its answer sets the first scan.
- 2026-11-28: first draft.
- 2026-11-28: D7 and D11 are now backed by a story form (MarketForge,
  `framework/manuals/story-form.md`), adopted in the first wiki (its R25). Offer that form as the
  default when either question is put.
- 2026-11-29: D12 added (documents with a notice), from the first wiki's rulings R39 and R40. The
  twin-or-production question (D5) was answered there as twin grade, in the sponsor's words "a sort
  of sales tool"; expect most first wikis to answer the same.
- 2026-11-28, revision 2, after the first sitting (the first wiki's rulings log): K1 gained a fallback
  for a sponsor with no case to share. K2 now asks who proposed the route and who accepted it. K4
  was rewritten from "which requirements are negotiable" to how requirements are written and what
  each is for, with the three kinds of specification recorded as a proposal for the next sponsor.
  D11 added (stories told by the sponsor). H list moved to the close, with acceptance asked for
  outright. Notes added for a general wiki.
