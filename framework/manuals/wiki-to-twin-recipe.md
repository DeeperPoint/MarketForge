---
title: Wiki to Twin — the Build Recipe
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-11-21'
summary: The build procedure for a new digital twin, starting with its domain wiki. Stages 0 to 6 (charter to the closed lint) and the optional Ask section are written from one worked wiki; stages 7 to 9 (pin, hand-over, deployment) are marked stubs until the twin wiring is finished.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Wiki to Twin — the Build Recipe

**You are standing up a digital twin for a new market. The first thing you build is its wiki.**

This is a procedure, written for a developer who has not built one before. You need an LLM coding
agent (Claude Code or an equivalent), git, Python, and access to someone who knows the market: the
sponsor. The recipe is written so that one person with an agent can run stages 0 to 6, and Ask. That is how
the worked example was built.

> ### Status: draft, and uneven on purpose
>
> Every stage carries a state. Read it before you rely on the stage.
>
> | State | Meaning |
> |---|---|
> | **Proven once** | Done in one wiki, the worked example (one worked wiki, on workplace cultures). One example is a candidate method, not a method |
> | **Built, not yet measured** | The tooling exists and runs; the evidence that it does its job is not in yet |
> | **Done by hand** | It was done, without a repeatable tool |
> | **Not written** | The work is under way elsewhere; this recipe does not describe it yet |
>
> Stages 0 to 6 and the optional Ask section are written. Stages 7 to 9 are stubs that state the intent and, where there is
> one, name the document that still governs them. The stages were written from the history of one wiki (the worked
> example).
> When this recipe is complete it replaces the reading path in
> [`../../BUILDING-A-TWIN.md`](../../BUILDING-A-TWIN.md); until then, that page stands for
> everything after stage 6.

---

## The whole path

```mermaid
flowchart LR
  S0[0 Charter] --> S1[1 Stand up] --> S2[2 Govern] --> S3[3 Seed] --> S4[4 Research in batches]
  S4 --> S5[5 Publish to read] --> S6[6 Close the lint]
  S6 --> S7[7 Pin the export] --> S8[8 Hand to the twin] --> S9[9 Assemble and deploy]
  S6 -.-> A("Ask · optional")
  A -. questions the wiki could not answer .-> S4
  S9 -. schema values and gates no page backs .-> S4
```

Stages 0 to 9 are the critical path. **Ask is beside it, not on it** (owner's ruling, 2026-11-21):
it is valuable, and a twin can be built without it.

| # | Stage | You finish with | Rough time in the worked example | State |
|---|---|---|---|---|
| 0 | Charter | One page: the market, its tasks, who will ask | Not done there; allow half a day | Hypothesis |
| 1 | Stand up | An empty wiki that validates | Part of day 1 | Proven once |
| 2 | Govern | A rules file of dated rulings | Days 1 to 2, amended to day 24 | Proven once |
| 3 | Seed | A dozen anchor pages; settled page types | Days 1 to 3 | Proven once |
| 4 | Research in batches | A sourced corpus; a filled path register | The bulk: about 45 batches | Proven once |
| 5 | Publish to read | A read-only site from a one-way export | Day 4, then one command | Proven once |
| 6 | Close the lint | A reviewed corpus, declared closed | One long day | Proven once |
| 7 | Pin the export | A versioned copy the twin reads | | Not written |
| 8 | Hand to the twin | Schema, population, route records, review | | Not written |
| 9 | Assemble and deploy | The running twin | | Not written |
| optional | Ask | A question page, and a list of what the wiki could not answer | About a week | Built, not yet measured |

**Two ideas run through every stage.** Read them before stage 0.

### The path register

Most tasks in a market have more than one way through them, and the people the market fails are
usually the ones who know only the obvious way. A worker with years in a trade and no certificate
is told "you need your ticket"; in fact several routes can recognize that skill, each granted by a
different body, each asking for different evidence. A wiki that records only the obvious way
reproduces the failure it was built to fix.

So from the first day you keep a **path register**: the list of tasks a participant has to get
through, and for each, the ways through it.

- **A task** is anything a participant must get done to complete a match: get a skill recognized,
  get to the site, pass a check, find a sponsor, raise a complaint.
- **A path** is one way to do it that some named authority grants or accepts.
- **A gate** is a task that one side states as a requirement ("ticket required"). Gates are the
  subset the matching engine will read. The method for gates is in
  [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md).

For each path, record who grants it, the citation, what it confers and what it does not, what is
still required (a facilitator, evidence, time, cost), and whether it is confirmed.

Report one line at any time:

> **Tasks listed · with two or more recorded paths · marked "none found" · not yet examined.**

Two rules, both already canon for gates, apply to every path:

1. **Record that a path exists. Never record that a person qualifies for it.** Eligibility is
   decided with the parties to a deal, not by the wiki.
2. **Never invent a path.** If you cannot name the authority, it is a lead, marked unconfirmed, or
   it is left out.

### The sponsor's decisions

You can run the mechanics. You cannot make the judgments. Each stage below lists what it **stops
for**: the points where you put a question to the sponsor and wait. Record every answer as a dated
ruling in the sponsor's own words. In the worked example, most rules in the rules file carry a date
and a quotation, and that record is what made the wiki defensible later.

---

## Stage 0 · Charter

**State: hypothesis.** The worked example had no charter; it inherited its scope from an earlier
wiki. This stage is here because a wiki built first, with no market question, has no end.

**Mission.** One page that says what the wiki is for.

**Steps.**

1. Answer the twelve intake questions in
   [`../specs/thin-market-demo-playbook.md`](../specs/thin-market-demo-playbook.md) section 3, as
   far as you can. A draft of
   [`../../verticals/_template/topic_descriptor.yaml`](../../verticals/_template/topic_descriptor.yaml)
   is a fine way to hold them. It will be finished from the wiki later, not now.
2. Write down the two sides of the market and the unit being matched.
3. Ask the sponsor where matches fail for reasons other than price. The sponsor guide's version of
   the question is the best one: the last ten times a plausible deal did not happen, what was the
   stated requirement, and what was the other side actually worried about?
4. From that, list the tasks. Beside each, write your first guess at its paths. This is version 1
   of the path register.
5. List the doors: the kinds of people who will bring questions to this wiki (in the worked
   example: a worker, an employer, a supporting agency, a researcher or policy maker).
6. Write what the wiki is **not**. The worked example's list: not a description of any group, not
   product design, not a place for engagement material.

**Done when** the page exists and the sponsor has read it.

**Stops for the sponsor:** the scope, and the list of where matches fail. Nobody else has it.

---

## Stage 1 · Stand up

**State: proven once.**

**Mission.** A repository with an empty wiki that passes validation.

**Steps.**

1. Create a private repository. Add `.claude/settings.json` enabling the wiki engine plugin:

   ```json
   {
     "extraKnownMarketplaces": {
       "marketforge": {
         "source": { "source": "github", "repo": "DeeperPoint/MarketForge" }
       }
     },
     "enabledPlugins": ["deeperpoint-wiki@marketforge"]
   }
   ```

2. Write `wiki.config.yaml` at the root. It is what makes this install your wiki. Its sections are
   `wiki` (name and root), `authority` (what wins when sources disagree), `classification` (what
   each page type is for), `types` (folder, required fields and allowed values per type), `ingest`
   (frontmatter, body sections, editorial rules), `lint` and `query`. Start from the engine
   README's "config contract"; leave the domain page types for stage 3.
3. Create the folders: `wiki/pages/` with one subfolder per type, `wiki/index.md`, `wiki/log.md`,
   and `intake/` outside the wiki.
4. Write a first `CLAUDE.md`: what the wiki is, what it is not (from the charter), the page types,
   the layout. The rules come in stage 2.
5. Ingest one source with `/deeperpoint-wiki:ingest` and run the validator:

   ```bash
   python <plugin>/scripts/validate_wiki.py --root .
   ```

**Done when** the validator passes and the one source page links from the index.

**Conventions that are method, not choice:** file names in `lower_snake_case`; every page starts
with frontmatter carrying `title` and `type`; the validator passes before every commit; the index
line for a page says what the page knows, not where it came from.

**Not built:** a scaffold command. Today you copy the layout from an existing wiki.

---

## Stage 2 · Govern

**State: proven once.** This stage starts on day 1 and is never quite finished. In the worked
example nine of twelve rules were written or amended in the first two days, and the twelfth
arrived on day 24 and was applied to the whole wiki the same day.

**Mission.** Rules written before the content, as dated rulings.

**Steps.** Put these five questions to the sponsor. Write each answer into `CLAUDE.md` as a
numbered rule with the date and the sponsor's words, and mirror the ones the agent must follow
during ingest into `wiki.config.yaml` under `ingest.rules`.

| # | Question | What the answer decides |
|---|---|---|
| 1 | What may a page cite? | Published sources only, or also documents received directly, and on what terms |
| 2 | What is sensitive, and how is it marked? | A folder, a file-name prefix, or the sponsor saying so; what a marked document may never leak into |
| 3 | Who must review what, and how is a review recorded? | Which pages need a reviewer from outside, the status values, who may set "reviewed" |
| 4 | What may be shared? | The meaning of `share:` on a page; the default for each page type |
| 5 | What never enters? | Correspondence, invented content, private knowledge, licensed text |

Then add the conventions that follow from the answers:

- **`share:` is set deliberately on every page.** It drives everything in stages 5 to 8.
- **Review is recorded by status and by role,** and only the sponsor records it. The agent never
  marks a page reviewed.
- **Uncertain claims carry an inline review flag** naming the kind of reviewer and the question. A
  flag invites review; it does not block the page.
- **Licensed standards are cited, not copied.** Cite the clause, ingest the issuer's public
  explanation. See [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) section 5.

**Done when** you can answer all five questions from the rules file alone.

**Stops for the sponsor:** all of it.

> **Do not copy another wiki's answers.** The worked example's rules (public sources are fair game;
> reviewers are anonymous; foreign policy precedents sit on country layers) are that sponsor's
> rulings for that domain. The questions transfer. The answers do not.

---

## Stage 3 · Seed

**State: proven once.**

**Mission.** A dozen anchor pages that settle what kinds of page this wiki has.

**Steps.**

1. Decide the main page type from the unit being matched. The worked example matches workers and
   employers across a cultural distance, so its unit is one workplace event told from both sides:
   the `scenario`. A capacity market's unit might be a process or a qualification.
2. **Fix the body sections of the main type.** Every scenario in the worked example has the same
   headings in the same order. This is what later let the Ask tool send a worker's question to
   "The worker's view" and offer the other side. Put the headings in `ingest.body_sections`.
3. Add types only when the rules force them. The worked example added `layer` and `comparison`
   because its rules required group-specific content to be kept apart and reviewed.
4. **Give every task page a "ways through" section,** one entry per path, with the fields from the
   path register. Decide now whether a task with several paths gets its own page (the worked
   example's "The doors into a first union job") or a section on a larger page.
5. Write the anchor pages by ingest, from sources, not from memory. Mark anything not yet checked
   against a source "to confirm".
6. If pages describe invented people or events, label them at the top as illustrative and
   fictional, from the first draft.

**Done when** the page types have held for a dozen pages without a new one being needed, and the
first tasks from the charter have pages.

**Stops for the sponsor:** the page types, and the share default for each.

**From the worked example.** Nine scenarios on day 1; 24 shared by day 3, each labelled a
fictional composite.

---

## Stage 4 · Research in batches

**State: proven once.** This is where the time goes.

**Mission.** Grow the corpus through one loop, and fill the path register as you go.

```mermaid
flowchart LR
  Q[A question or a gap] --> N[Intake note] --> D[Sponsor's numbered decisions]
  D --> I[Ingest] --> V[Validate] --> L[Lint] --> Q
```

**The loop.**

1. **Name the batch.** One topic, one letter and number. The worked example ran about 45 (for
   example Y2, "the driver's licence and getting to work").
2. **Research into an intake note,** in `intake/`, never under `wiki/`. No page may cite an intake
   note. A good note contains:
   - a status line saying it is not ingested;
   - each source with its **read depth** (in full, one page, abstract, search result, blocked);
   - exact quotations, checked against the downloaded text;
   - discrepancies recorded, not resolved;
   - **what was not found;**
   - a proposed ingest plan, marked unapproved;
   - recommendations for the sponsor, each a numbered decision.
3. **The sponsor decides.** Record each decision with an identifier (the worked example used forms
   like Y2-D1). Material that fails a decision is held with a note saying why, not deleted.
4. **Ingest** the approved plan: source pages first, then the pages that cite them, then the index
   and the log.
5. **Validate, commit, lint.** Run `/deeperpoint-wiki:lint` after every applied note. The
   validator checks form; the lint checks sense. In the worked example, half of what a lint pass
   found had been caused by the ingest that preceded it.

**For the path register, in every batch:** when a source describes a way through a task, add the
path with its authority and citation. When a search for alternatives finds none, write "none
found" with the date and what was searched. A blank is not the same as "none found".

**Done when** every task in the charter has sourced pages, and every row of the register is filled
or marked "none found".

**Stops for the sponsor:** approving each ingest plan; every numbered decision; whether a path is
real.

**Where the sources and the sponsor's memory disagree, the sources win,** and the note says so.
The worked example's curator tutorial records a case.

**Not built:** intake notes carry their status as prose, so nothing can list what is waiting on
the sponsor. Structured frontmatter on intake notes, and a status script, are wanted.

---

## Stage 5 · Publish to read

**State: proven once.** The tooling lives in the worked example's repository, which is not public,
and is not yet packaged.

**Mission.** A read-only site that invited readers can open, built from a one-way export.

**Steps.**

1. Write the export: copy only pages with `share: yes` into a build folder. Never export intake,
   project workspaces, reference documents or the log.
2. Put a **guard** on the export that stops it when a page would carry something that must not
   leave: a reviewer's name, an internal path, an engagement's name, a file marked sensitive.
3. Build a static site from the export and serve it read-only behind a login for a named list of
   readers.
4. Make publishing one command that takes a one-line note for readers and records which pages were
   added, revised or withdrawn. Show that record on the site.
5. Write a short tutorial for readers.

**Done when** an invited reader can log in and read, and you can republish with one command.

**Stops for the sponsor:** who is invited; whether unreviewed material goes out and with what
notice on it.

**From the worked example.** An export script with its guard, a one-command publish script, and a
"What's new" page. First publish on day 4 with 212 pages. Do this early: readers' corrections are research
input, and the export guard is reused by every later stage.

---

## Stage 6 · Close the lint

**State: proven once.**

**Mission.** One complete review of the corpus, applied and declared closed, before anything is
built on top of the pages.

**Steps.**

1. **Scripted checks** over every page: links, frontmatter, share values, anything the guard would
   refuse.
2. **Read the corpus in clusters** (by page type or topic). For each cluster, write the findings
   first, then apply them.
3. **Path register check:** list every task with fewer than two paths and no "none found".
4. **An independent review** of the edits you just made, by a reviewer that did not make them.
5. Record the close in the log and publish.

**Done when** the scripted checks pass, every cluster has been read, and the independent review's
findings are applied.

**Why before the pin, and before Ask.** Ask addresses pages by section heading and stores its answers. Headings
and wording that move afterwards invalidate both.

**From the worked example.** Three passes in one day over 456 shared pages: scripted checks, seven
clusters, an independent review of eleven findings.

---

## Ask · optional, beside the path

**Not a stage.** Ask is not on the critical path (owner's ruling, 2026-11-21). A twin and a
marketplace can be built without it. It is described here, after the lint closes, because that is
the earliest point at which it is worth running: as an early check on the wiki, for a time, or as
a service that is kept. The same service can also be offered inside the twin and the marketplace.

**State: built, not yet measured.** The page and its answering service exist in the worked
example. The evidence that testers' questions improve the wiki is not in yet, and the tool is not
yet separable from that wiki's content.

**Mission.** Find out whether the wiki answers the questions real people bring to it, and turn
what it cannot answer into the next research batches.

Ask and the twin are two faces of one corpus. Ask satisfies someone who wants to know something.
The twin shows a match being made. A sponsor can see Ask weeks before a twin exists, and the two
can run side by side.

### Ask, part A. The question tree (required if you run Ask)

Write this before any code. It is a check in its own right.

1. Take the doors from the charter.
2. Under each door, write the paths a person of that kind walks, and under each path the questions
   they would ask, in their words.
3. For each question, name the page sections that answer it.
4. Include, for every task in the path register, one question of the form **"is there another
   way?"**

A door with nothing behind it, or a question with no section to point at, is a gap you found for
nothing. Send it back to stage 4. The worked example's tree has four doors, 22 paths and 241
questions.

### Ask, part B. The page and stored answers (recommended)

1. Build a page that shows the tree and, for each question, the cited sections.
2. Generate an answer to each tree question at publish time and store it. Stored answers let you
   compare models, and compare the wiki before and after a batch, on a fixed set.
3. Have the sponsor read the stored answers for at least one door before anyone else sees them.

### Ask, part C. The live box and the log (when testers or a sponsor are involved)

1. Add a box for the reader's own question, answered under the same rules as the tree.
2. Log every question, marked as tree or composed. Tree questions give comparability; composed
   questions surface the edge cases.
3. Mine the log: every question answered "not in the wiki" becomes an intake item or a recorded
   decision not to cover it.

### The rules every answer obeys

- It is made only from the published export.
- Every citation resolves to a section the model was shown.
- Where the sections fall short, the answer says "not in the wiki".
- The export guard runs on every answer.
- It says that a path exists; it never says the reader, or the reader's client, qualifies.
- A publish stops if a tree question no longer resolves to a page and heading.

### Parameters are not knowledge

Facts that change on their own clock (places, distances, prices, fees, phone numbers) belong in
tables with their own sources and licences, not in prose. Add a check that stops the publish when a
page and a table disagree. The worked example moved these out late; do it when the first one
appears.

### Decide: a check, or a service?

Ask may be worth keeping for its own sake, with no twin involved, wherever people need to be
informed about a domain: a broker answering for clients, a software marketplace helping its users,
a person finding their own way, or any setting whose purpose is to educate. If the sponsor wants
that, Ask stops being a test and takes on duties a test does not have:

| Duty | Why it matters for a standing service |
|---|---|
| **Existence, not eligibility** | People will ask about a specific case, their own or someone else's. The answer names the paths and what each requires, and stops there |
| **Freshness** | Fees, contacts and programme details go stale. Dated reference pages and parameter tables need an owner and a review date |
| **Privacy of the question** | A question may describe a person, the asker or a third party. Tell users not to enter identifying details, scrub what can be scrubbed, and set a retention period for the log |
| **Availability** | If the answering service is down, the tree and the cited sections should still work |
| **Someone to tell** | A way to report a wrong answer, and a person who reads the reports |

**Done when** (proposed; the worked example has not reached it): every tree question has a stored
answer the sponsor has read; people from each door have used it; the share of questions answered
"not in the wiki" is known; each such question has been dealt with.

**Stops for the sponsor:** the page's wording; reading the stored answers; who is invited; the
spending cap; check or service.

**What Ask does not tell you.** It tests whether the wiki can answer and whether paths are
recorded. It does not test the vocabulary against a schema, and it does not test matching. A good
Ask is not a ready twin.

**Cost in the worked example.** About a week of work for the first version. Model selection cost
$4.00 against a $50 cap, using open models through a hosted API with data collection denied, and a
daily spending cap in service.

---

## Stage 7 · Pin the export

**State: not written.** The intent: the twin reads the wiki's shareable export at a named commit,
never the working tree, and records the pin in a provenance file. The working notes behind this
stage are not part of the public repository, so until it is written there is nothing further to
point to.

## Stage 8 · Hand to the twin

**State: not written.** The intent: infer a starting schema from the wiki once and own it by hand
afterwards; report drift both ways on every wiki change; draw the synthetic population from the
wiki's figures; turn the path register's gate rows into the route records the matcher reads; have
someone from the domain check the population for plausibility. Until this stage is written, see
[`../../BUILDING-A-TWIN.md`](../../BUILDING-A-TWIN.md) phases 3 and 4.

## Stage 9 · Assemble and deploy

**State: not written.** Until it is, the Mode 1 and Mode 2 admin manuals govern this stage. They
are not yet published and will follow once corrected; check anything you build against the running
engine.

---

## Where help is wanted

Each of these is a gap this recipe had to work around. They are listed so that a contributor can
pick one up.

| Gap | Stage | What would close it |
|---|---|---|
| No scaffold | 1 | A template repository or a command that creates the layout, config and rules skeleton |
| Intake status is prose | 4 | Frontmatter on intake notes, and a script that lists what is waiting on the sponsor |
| Export and publish live in one wiki | 5 | The export, guard and publish command packaged for any wiki |
| No path register check | 6 | A script that reads "ways through" sections and reports the four counts |
| Ask is tied to one wiki | 7 | The engine separated from the content, after testers have used the first one |
| The log is not mined | 7 | The script that turns unanswered questions into intake items |
| The starting-schema step is untried on a wiki | 9 | CommonContext's `build_from_inputs.py` proposes a domain schema from curated documents. Neither twin has run it on wiki pages; both schemas were written by hand. Wanted: a tested run on a wiki export, with the result edited by a person |
| Drift is reported one way only | 9 | Wiki terms the schema lacks, alongside schema values no page backs |
| No curator's view | 4 to 7 | A read-only view of intake, held material and publish history for a non-developer |

---

## Keeping this recipe honest

1. **Every stage keeps its state label** until a second wiki has been through it.
2. **Whoever runs a stage records where the recipe failed them:** a step that was ambiguous, a
   step skipped because they already knew something, a judgment with no rule, something the
   tooling could not do. One line each is enough. For work that arrives as pull requests, one line
   in the description ("what the documents got wrong or did not say") does it, and the lines are
   gathered at the next revision.
3. **Revise after a build, not during one,** and say what the previous version got wrong.
4. **The passing grade** is the sponsor guide's: someone builds a working market from this without
   asking a question it did not anticipate.

## See also

- [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) — the sponsor's companion: what only the sponsor can do
- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the method for gates, which the path register generalizes

The worked example's own documents (its curator tutorial for the stage 4 loop, and the design of
the first Ask) belong to a private repository and are not published.
