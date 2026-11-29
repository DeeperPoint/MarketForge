<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# [Market name] — Wiki Charter

> **Status of this template: work in progress.** It was written from one charter, for one market,
> and has since been used for a general wiki; neither has yet been through a whole build. Treat every section as a question about whether it is
> needed, and record where it failed you. It will change as the details are settled.
>
> This is the form the wiki engine's `charter` skill fills in. It can also be filled in by hand.
> Paths below are in the MarketForge repository.

**What this is.** Stage 0 of the build recipe (`framework/manuals/wiki-to-twin-recipe.md`):
one page that says what the wiki is for, written before any page of the wiki. Copy it into the
wiki's own repository as `CHARTER.md`, fill it in, and put the open questions to the sponsor in a
sitting. It is done when the sponsor has ruled on section 8.

**How to fill it in.** Mark every line with where it came from, so the sponsor can see what was
decided and what was guessed:

- **[record]** already written down somewhere; name the file
- **[ruling]** the sponsor's decision, with the date and their words
- **[proposal]** your suggestion, for the sponsor to strike or correct

The market's facts (roles, tradeable unit, gates, vocabulary) are held in
`topic_descriptor.yaml`. This page does not repeat them. It adds what the
descriptor does not ask: what the wiki must know, and where its edges are.

---

## 1. The market

Four lines, each pointing at the descriptor for detail.

*For a general wiki (one that several markets draw on), head this section "What this wiki serves"
and give instead: the subject, the markets drawing on it today, the markets that may, the place,
and the sector so far.*

- **Two sides.** [Who holds the capacity; who needs it.]
- **What is matched.** [The unit that changes hands.]
- **Third parties.** [The facilitators who make a deal possible.]
- **Place.** [Geography and regulatory regime.]

## 2. Which wiki holds what

*Fill this in only if the market's industry has, or will have, a general wiki that several markets
draw on. If this is the only wiki, write "one wiki" and go to section 3.*

The split is by **specificity**: would the page still be true if a different market in the same
industry were reading it?

| Goes in the general wiki | Goes in this market's wiki |
|---|---|
| True of the industry whoever is trading: its processes, equipment, materials, standards, what a certificate attests to | True only of this kind of deal: how it is contracted, priced and insured, who carries which risk, what the supply chain around it requires |
| The document that grants a way round a requirement | The record that the way round answers one of this market's gates |
| Cost drivers | This market's rates and ranges, as dated tables |
| Real cases of general interest | This market's stories |

Two rules go with the split:

1. **How good the evidence is does not decide where a page lives.** It is a label on the page, in
   both wikis.
2. **The general wiki grows only when a page here needs something from it.** A subject has no end;
   a market's list of tasks does. Let the tasks in section 4 set the general wiki's scope.

## 3. What the wiki must know

Five kinds of knowledge. Say where each stands today, with a number where there is one. "Nothing
recorded" is an answer.

| Kind | What it is | Today |
|---|---|---|
| **Standards and regulations** | The rules that govern a deal, and what each one attests to | |
| **Ways round** | Other ways to satisfy a requirement in full when the stated form of it blocks a deal that should happen. A way round does not relax the requirement. Say what each requirement is for and which kind it is (the exact thing, the outcome, or a controlled process; see the question bank, K4). Method: `framework/process/alternative-route-acquisition.md` | |
| **Soft issues** | The worries, habits and incentives that make a deal more or less likely to succeed, though no rule mentions them | |
| **Costs** | The numbers that rule a deal in or out. Kept as dated tables with their own sources, not as prose | |
| **Stories** | Accounts of a deal or a failure, real or constructed. Every story says which it is: real, composite, imagined or speculative. Form: `framework/manuals/story-form.md` | |

Most wikis stall with the first kind only. The second and third are where a thin market's deals
are lost, and the third exists in no document: it comes from the sponsor (section 8, question 1).

## 4. Tasks and paths, version 1

*For a general wiki, head this section "Whose tasks set the scope". A general wiki has no task list
of its own. List each market that draws on it, how many tasks that market has listed, and where its
charter is. A page is in scope when a listed task of a named market needs it.*

A **task** is anything a participant must get done for a match to complete. A **path** is one way
to do it that some named authority grants or accepts. List the tasks, and beside each your first
count of paths. This is version 1 of the recipe's path register.

Start with the hard gates from the descriptor. Then walk the deal from first contact to payment
and add the tasks that are not gates: agreeing a price, writing the contract, proving the first
delivery, moving the goods, insuring them, getting paid, getting a third party's consent.

| # | Task | Paths recorded |
|---|---|---|
| 1 | | [a number, "none found" with the date, or "not examined"] |

Report the line the recipe asks for:

> **Tasks listed · with two or more paths · marked "none found" · not yet examined.**

## 5. Who will bring questions (the doors)

The kinds of people who will ask this wiki something. Usually one per side, the facilitators, and
whoever decides whether to run the market.

## 6. What this wiki is not

Write the list. Four lines apply to almost every market; add the ones specific to yours.

- Not a statement that anyone qualifies for a path. It records that the path exists.
- Not a copy of any licensed standard. It cites the clause and reads the public explanation.
- Not the marketplace's schema, population or scoring.
- Not the place for one party's own instructions. What a customer, a supplier or an intermediary
  requires for its own deals is asked for by the matching engine before it explores matches. What a
  party issues to stand across all its orders (general terms, quality manuals, clause libraries,
  model contracts) is in scope, and is described as a starting position.
- [If section 2 applies] Not a general reference for the industry. That is the other wiki.

## 7. Size watch

A wiki that grows past what its curator can read is no longer curated. Size does not slow
matching, and indexed search copes with far more text than a wiki holds. What fails first is
curation: the agent finds pages through the index, one line per page, and lint and stale pages
grow with the count. Record these numbers now, at every lint close, and whenever a pinned copy of
another wiki is advanced.

| Number | What it warns of | Today |
|---|---|---|
| Pages in each wiki | Total curation load | |
| Length of each index | The agent can no longer route through it | |
| General-wiki pages that no market's wiki links to | The general wiki growing ahead of any market's need | |

Where a general wiki is shared, a market's build should load a **selection** from it (the pages
this wiki links to, and the pages the schema cites), not the whole of it.

No thresholds are given here. There is not yet evidence for where an index stops working. Set
limits when the numbers give you a reason.

## 8. The sponsor's rulings

The questions are in `question-bank.md`, beside this template, in three kinds: what only the
sponsor knows (K), what the sponsor decides (D), and housekeeping defaults (H). Add the questions
this market raises that the bank does not hold.

Each answer is recorded in `RULINGS.md`, beside this charter, as a dated ruling in the sponsor's
words. This section keeps the count and the open list.

> **Entries recorded N. Questions: ruled · default accepted · gaps · referred · put, not taken up ·
> not yet put.**

Then four lists, kept current at the close of each sitting: **what can start now** (each item names
the rulings it depends on), **what is blocked** and on which question, **who to interview next**,
and **for the next sitting** (questions not taken up, readings the sponsor has not confirmed, pages
the sponsor asked for).

**Grade.** [Twin or production, with the date of the ruling. At twin grade, unconfirmed items are
allowed and marked. At either grade: no invented sources, no invented ways round, every constructed
story labelled.]

