<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# [Market name] — Wiki Charter

> **Status of this template: hypothesis.** It was written from one charter, for one market, and
> that charter has not yet been through a build. Treat every section as a question about whether
> it is needed, and record where it failed you
> ([recipe, "Keeping this recipe honest"](../../framework/manuals/wiki-to-twin-recipe.md#keeping-this-recipe-honest)).

**What this is.** Stage 0 of the [build recipe](../../framework/manuals/wiki-to-twin-recipe.md):
one page that says what the wiki is for, written before any page of the wiki. Copy it into the
wiki's own repository, fill it in, and have the sponsor read it. It is done when the sponsor has
answered the questions in section 8.

**How to fill it in.** Mark every line with where it came from, so the sponsor can see what was
decided and what was guessed:

- **[record]** already written down somewhere; name the file
- **[ruling]** the sponsor's decision, with the date and their words
- **[proposal]** your suggestion, for the sponsor to strike or correct

The market's facts (roles, tradeable unit, gates, vocabulary) are held in
[`topic_descriptor.yaml`](topic_descriptor.yaml). This page does not repeat them. It adds what the
descriptor does not ask: what the wiki must know, and where its edges are.

---

## 1. The market

Four lines, each pointing at the descriptor for detail.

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
| **Ways round** | The legitimate alternatives when a stated requirement blocks a deal that should happen. Method: [`alternative-route-acquisition.md`](../../framework/process/alternative-route-acquisition.md) | |
| **Soft issues** | The worries, habits and incentives that make a deal more or less likely to succeed, though no rule mentions them | |
| **Costs** | The numbers that rule a deal in or out. Kept as dated tables with their own sources, not as prose | |
| **Stories** | Accounts of a deal or a failure, real or constructed. Every story says which it is: real, composite, imagined or speculative | |

Most wikis stall with the first kind only. The second and third are where a thin market's deals
are lost, and the third exists in no document: it comes from the sponsor (section 8, question 1).

## 4. Tasks and paths, version 1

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

## 8. Questions only the sponsor can answer

Put these to the sponsor and record each answer as a dated ruling in their words.

1. **Where do these deals die?** Think of plausible deals that did not happen for a reason other
   than price. For each: what was the stated requirement, and what was the other side actually
   worried about? The second answer is the source of the soft issues.
2. **Soft issues.** List the candidates you have guessed, as proposals. Which are real, and what
   is missing?
3. **Costs.** Which numbers rule a deal in or out? Which published references does the sponsor
   trust, and how stale do they get?
4. **Tasks.** Strike, correct or add to section 4.
5. **Stories.** May the wiki hold constructed stories, and how must each be labelled where a
   reader meets it?
6. **Sharing and review.** What is kept from outside readers? Who reviews a page before it is
   treated as reviewed?
7. [If section 2 applies] **The split.** Does the table in section 2 put anything in the wrong
   wiki for this market?
