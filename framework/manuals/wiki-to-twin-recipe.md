---
title: MarketForge Build Recipe — from an idea to a twin or installation
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-12-27'
summary: The build recipe for any new twin or installation, from the idea through its wikis to the running market. Stage I (idea), stages 0 to 6 (charter to the closed lint) and the optional Ask section are written from two worked wikis; track F (the market's front end, beside stages 0 to 8) is written from two twins' screens; stage 7 (pin) is built once in the job-matching twin, not yet in use; stages 8 and 9 (hand-over, deployment) are marked stubs until the twin wiring is finished. Stage E (experiment and refine) and the installation section are outlines nobody has followed. Work in progress.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge Build Recipe — from an idea to a twin or installation

> **Work in progress.** This recipe is a draft. It is being tried on real builds and will be
> updated as the details are settled, so expect it to change. Every stage says how far it has got
> (the table below); stages 8 and 9 are not written yet. Where it failed you, say so in an issue on
> this repository.

**You have an idea for a market. MarketForge is the build recipe for any new twin or installation of it. The
first thing you build is its knowledge, and that usually means a wiki.**

This is a procedure, written for a developer who has not built one before. You need an LLM coding
agent (Claude Code or an equivalent), git, Python, and access to someone who knows the market: the
sponsor. The recipe is written so that one person with an agent can run stage I, stages 0 to 6, and
Ask. That is how both worked examples were built.

**AI is a key tool for both assembly and refinement.** There is no finished product to configure, because
thin markets differ too much from one another for one set of options to foresee. You and your agent assemble this market's wiki,
twin and marketplace from the shared tools, then change them as the sponsor learns what works (stage E). The agent
drafts and builds. The sponsor decides what the market needs, and people who know the trade check what the agent
produced before anyone relies on it.

**Knowledge lives in more than one place.** A market usually draws on a **general wiki** for its
field, which several markets share, and keeps a smaller **market wiki** inside its twin; what one
participant is and wants lives in the marketplace, not in either wiki. The
[knowledge organization manual](knowledge-organization-manual.md) names the places and says what
goes where. Stage I decides which places a new market needs. Stages 0 to 6 build a wiki of either
kind.

> ### Status: draft, and uneven on purpose
>
> Every stage carries a state. Read it before you rely on the stage.
>
> | State | Meaning |
> |---|---|
> | **Proven in two wikis** | Done in both worked examples |
> | **Proven once** | Done in one wiki. One example is a candidate method, not a method |
> | **Built, not yet measured** | The tooling exists and runs; the evidence that it does its job is not in yet |
> | **Done by hand** | It was done, without a repeatable tool |
> | **Not written** | The work is under way elsewhere; this recipe does not describe it yet |
> | **Outline, not tried** | Written in general terms; nobody has followed it |
>
> **The two worked examples.** The first is a wiki on workplace cultures, from whose history stages
> 1 to 6 were written. The second is a general wiki on precision manufacturing, which since
> 2026-11-28 has been through stages 0, 2, 4 and 6 with the charter and scan skills; what it changed
> is marked in each stage. Both are private repositories.
>
> Stage I, stages 0 to 6, the front-end track (F) and the optional Ask section are written. Track F
> is drawn from the screens of two twins, not from the wikis. Stage 7 is built once and not yet in use.
> Stages 8 and 9 are stubs that state the intent and, where there is one, name the document that still governs them. Stage E
> (experiment and refine) and the installation section are outlines.
> [`../../BUILDING-A-TWIN.md`](../../BUILDING-A-TWIN.md) is the index of the whole suite: every
> document, in the order the work happens, with its state.

---

## What the recipe puts together

An AI coding agent follows the recipe, uses DeeperPoint's tools where they fit the market, and builds
the rest. The market application layer, meaning the screens and any services particular to the
market, is always built for the market.

| Stage | DeeperPoint tool | Built for the market |
|---|---|---|
| I · Idea | None needed | The idea and the anchor story |
| 0 to 6 · The wiki | [Wiki engine](../../plugins/deeperpoint-wiki/README.md) | The wiki |
| 7 and 8 · Pin and hand over | CommonContext, ClientSynth, Cosolvent | Vocabulary, schema, routes, a checked population |
| F · Front end | Cosolvent's API, which the screens call | The front end |
| R · Risk handling | The wiki engine, for the protection pages; Cosolvent, for the terms a deal records | The protection pages; the market's own services, where the sponsor wants them |
| 9 · Assemble and deploy | Cosolvent | The running twin |
| E · Experiment and refine | The same tools, run again after each change | The sponsor's questions, a set of judged pairs, a record of what was tried |
| Installation | Cosolvent, CommonContext | A front end for daily use, accounts, terms |

---

## The whole path

```mermaid
flowchart LR
  SI[I Idea] --> S0[0 Charter] --> S1[1 Stand up] --> S2[2 Govern] --> S3[3 Seed] --> S4[4 Research in batches]
  S4 --> S5[5 Publish to read] --> S6[6 Close the lint]
  S6 --> S7[7 Pin the export] --> S8[8 Hand to the twin] --> S9[9 Assemble and deploy]
  SI --> F[F Front end, beside 0 to 8] --> S9
  SI --> R[R Risk handling, beside 0 to 8] --> S9
  S8 -. frozen schema, population .-> F
  S6 -.-> A("Ask · optional")
  A -. questions the wiki could not answer .-> S4
  S9 -. schema values and gates no page backs .-> S4
  S9 --> SE[E Experiment and refine, outline]
  SE -. change wiki, users, rules or screens .-> S4
  SE --> IN[Installation, outline]
  S6 -. without a twin: not recommended .-> IN
```

Stage I and stages 0 to 9 are the critical path to a twin. Stage E is where the sponsor and developer
learn from it, and an installation normally follows.
A sponsor may go straight to an [installation](#installation--a-marketplace-for-real-participants),
which is not recommended. **The front-end track runs beside stages 0 to 8**:
it starts from the anchor story at the end of stage I and joins the twin at stage 9. **Ask is beside
the path, not on it** (owner's ruling, 2026-11-21): it is valuable, and a twin can be built without
it.

| # | Stage | You finish with | Rough time in the worked examples | State |
|---|---|---|---|---|
| I | Idea | A paragraph, an anchor story, where the knowledge will live, a decision to build | Not measured | Done by hand |
| 0 | Charter | One page: what the wiki serves, what it must know, who will ask; a log of the sponsor's rulings | First example: none. Second: two sittings | Proven once |
| 1 | Stand up | An empty wiki that validates | Part of day 1 | Proven once |
| 2 | Govern | Dated rulings in the sponsor's words; the agent's house rules | Days 1 to 2, amended to day 24; in the second example, alongside the charter | Proven in two wikis |
| 3 | Seed | A dozen anchor pages; settled page types | Days 1 to 3 | Proven once |
| 4 | Research in batches | A sourced corpus; a filled path register | First example: about 45 batches. Second: nine scans over two days | Proven in two wikis |
| 5 | Publish to read | A read-only site from a one-way export | Day 4, then one command | Proven once |
| 6 | Close the lint | A reviewed corpus, declared closed | One long day | Proven once; a second lint run, not declared closed |
| 7 | Pin the export | A versioned copy the twin reads | | Built once, not yet in use |
| 8 | Hand to the twin | Schema, population, route records, review | | Not written |
| F | Front end, beside 0 to 8 | The seven screens in the market's words and look, walking the anchor story | First twin: three files. Second: three shapes in its first week, then about three weeks of logged changes | Done by hand, in two twins |
| R | Risk handling, beside 0 to 8 | A protection page for each outside risk that binds; the sponsor's decision on how far the marketplace goes | | Outline, not tried |
| 9 | Assemble and deploy | The running twin | | Not written |
| E | Experiment and refine, after 9 | A design the sponsor has tried and changed; a record; a decision to go ahead, change or stop | Not measured, and not in the build estimates | Outline, not tried |
| after E | Installation | A marketplace that real participants use | | Outline, not tried |
| optional | Ask | A question page, and a list of what the wiki could not answer | About a week | Built, not yet measured |

**There is no template to copy** (owner's ruling, 2026-11-30). A twin or an installation is assembled
by an AI coding agent following this recipe, and the result is checked. What must behave identically in every twin
belongs in the engines. The checks are not written, and neither are stages 8 and 9; stage 7 is built once.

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

## Stage I · Idea

**State: done by hand.** Every twin so far began as an idea worked up this way, but no procedure was
written down before this version. The steps are drawn from the reading path and from the decisions
taken for the second worked example.

**Mission.** Decide whether an idea is worth a twin, and where its knowledge will live.

**Steps.**

1. **Write the idea in one paragraph:** the two sides, the unit being matched, and why matches that
   should happen do not. The suppression mechanisms in
   [the playbook](../specs/thin-market-demo-playbook.md), sections 1 to 3, are the
   checklist.
2. **Optionally, a marketmap.** A teardown of the idea against the thin-market framework tests it
   before any wiki work (`/generate-marketmap`; `/batch-marketmap` runs several models). It is
   optional (owner's ruling, 2026-11-29): an idea the sponsor already knows well can go straight
   on. The teardown tooling is not public.
3. **Write the anchor story.** The proven order is story, then prospectus, then schema, then an
   alignment review, and the story is the demo's acceptance test: a twin that would reject its own
   flagship characters has failed before it ships. A constructed story is labelled as constructed
   from the first draft (the [story form](story-form.md)). The story is also the
   script for the screens: it starts the front-end track ([track F](#track-f--the-front-end-beside-stages-0-to-8)),
   which runs beside stages 0 to 8.
4. **Enter it in the Opportunity Catalog** (`/add-catalog-entry`), so that the idea can be found
   beside the others. The catalog tooling is not public.
5. **Decide where the knowledge will live.** Run the decision sequence in the
   [knowledge organization manual](knowledge-organization-manual.md), section 3, over the main
   kinds of knowledge the idea needs. The usual answer is a general wiki for the field, a market
   wiki inside the twin, and profiles and requests in the marketplace. If a general wiki for the
   field already exists, the market draws on it: stages 0 to 6 are run for the market wiki, and the
   general wiki gets new scan topics through its own stage 4.
6. **Decide the grade.** A twin is for testing, teaching and demonstration; an installation (a
   production marketplace) is one where real people act on what it says, and its standards are stricter
   (knowledge organization manual, section 7). Most first builds are twins. A sponsor may go straight
   to an [installation](#installation--a-marketplace-for-real-participants); that is not recommended.

**Done when** the paragraph and the anchor story exist, the places the knowledge will live are
named, and the sponsor has decided to build.

**Stops for the sponsor:** whether to build at all; the grade; whether a general wiki is built or
drawn on.

---

## Stage 0 · Charter

**State: proven once.** The first worked example had no charter; it inherited its scope from an
earlier wiki. The second was chartered with the wiki engine's `charter` skill in two sittings, on 2026-11-28
and 2026-11-29, and the skill was revised between them. A wiki built first, with no market question,
has no end.

**Mission.** One page that says what the wiki is for, and a log of the sponsor's answers in the
sponsor's own words.

**Steps.**

1. **Say which kind of wiki it is.** A market wiki serves one kind of deal: it has two sides, a unit
   and a list of tasks. A general wiki holds what is true of a field whoever is trading: it has no
   sides and no task list of its own, and its scope is set by the markets that draw on it.
2. **Run [`/deeperpoint-wiki:charter`](../../plugins/deeperpoint-wiki/skills/charter/SKILL.md).**
   It reads what already exists, drafts the charter from
   [`charter-template.md`](../../plugins/deeperpoint-wiki/skills/charter/charter-template.md) with
   every line marked record, ruling or proposal, and then interviews the sponsor one question at a
   time from [`question-bank.md`](../../plugins/deeperpoint-wiki/skills/charter/question-bank.md).
   Each answer is recorded
   at once, word for word, in `RULINGS.md` beside `CHARTER.md`.
3. **First sitting: what only the sponsor knows.** Where matches fail for reasons other than price
   (the sponsor guide's version of the question is the best one: the last ten times a plausible
   deal did not happen, what was the stated requirement, and what was the other side actually
   worried about?); a deal that happened by an unexpected route; what people worry about that no
   rule mentions; how requirements are written and what each is for; the numbers that decide a
   deal; who else to ask.
4. **From the answers,** list the tasks with a first guess at their paths (version 1 of the path
   register), the doors (the kinds of people who will bring questions), and what the wiki is
   **not**. For a market wiki, answer the twelve intake questions in
   [the playbook](../specs/thin-market-demo-playbook.md) section 3 as far as you can; a
   draft of [`topic_descriptor.yaml`](../reference/topic_descriptor.yaml) holds them.
5. **Second sitting, after the first research batch: the decisions,** each offered with a default
   (scope, place, growth, depth, grade, stories, naming real parties, outside readers, review,
   documents carrying a notice), then the housekeeping defaults in one go. In the second example
   about half of the decisions had been answered between sittings, on the scans' findings; strike
   those before the sitting.

**What the second example taught the interview.**

- If the sponsor has no case to share, ask what they have seen happen again and again, and where it
  is written down; then read it.
- A reading of an answer is a proposal until the sponsor says yes to it. State it plainly enough to
  be wrong: a clear wrong reading draws a precise correction.
- Put at most three numbered proposals in a message, one matter each, and ask for the answer by
  number.
- A default that suits a production marketplace can be wrong for a twin. The sponsor refused
  "nothing is shared until marked" and ruled the twin's wiki open by default.

**Done when** every question has been put and its state recorded (ruled, default accepted, gap,
referred), and the sponsor has read the charter.

**Stops for the sponsor:** all of it. Nobody else has it.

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

**State: proven in two wikis.** This stage starts on day 1 and is never quite finished. In the
first worked example nine of twelve rules were written or amended in the first two days, and the
twelfth arrived on day 24 and was applied to the whole wiki the same day. In the second, most of the
answers came in the charter sittings and in rulings on scan findings.

**Mission.** Rules written before the content, as dated rulings.

**Steps.** Put these questions to the sponsor, unless the charter sittings have already answered
them. Write each answer as a dated ruling in the sponsor's words (numbered rules in `CLAUDE.md` in
the first example, entries in `RULINGS.md` in the second), and mirror the ones the agent must follow
during ingest into `wiki.config.yaml` under `ingest.rules`.

| # | Question | What the answer decides |
|---|---|---|
| 1 | What may a page cite? | Published sources only, or also documents received directly, and on what terms |
| 2 | What is sensitive, and how is it marked? | A folder, a file-name prefix, or the sponsor saying so; what a marked document may never leak into |
| 3 | Who must review what, and how is a review recorded? | Which pages need a reviewer from outside, the status values, who may set "reviewed" |
| 4 | What may be shared? | The meaning of `share:` on a page; the default for each page type |
| 5 | What never enters? | Correspondence, invented content, private knowledge, licensed text |
| 6 | What of a public document that carries a notice? | Whether a proprietary or confidentiality warning keeps the publisher's name out of every answer, and whether a copyright-only notice changes anything |
| 7 | May the wiki hold constructed stories, and how is each labelled? | The story form's labels; that a constructed story is never evidence; which tools may use one |
| 8 | When may a real firm or person be named? | Public record only, or also with consent; what is anonymised when a party tells the wiki something |
| 9 | Twin or production grade? | Whether unconfirmed items may stand, visibly marked; what a production sponsor would change |

Then add the conventions that follow from the answers:

- **`share:` is set deliberately on every page.** It drives everything in stages 5 to 8.
- **Review is recorded by status and by role,** and only the sponsor records it. The agent never
  marks a page reviewed.
- **Uncertain claims carry an inline review flag** naming the kind of reviewer and the question. A
  flag invites review; it does not block the page.
- **Licensed standards are cited, not copied.** Cite the clause, ingest the issuer's public
  explanation. See [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) section 5.

**House rules learned in the second example,** worth adopting as defaults in `ingest.rules`. Each
was added after a lint found the failure it prevents:

- **Reconcile on ingest.** When a section is added to a page, re-read the page's opening and its
  index entry in the same pass. Appending without it left one page saying a thing and its opposite.
- **One owner page per fact,** a sentence and a link everywhere else. The same fact had been
  explained on up to five pages.
- **No counts and no change history in page bodies.** They go stale at the next ingest.
- **Line citations point into source pages only;** a citation into a page that changes names its
  heading.
- **A concept page stays under about 250 lines.** Past that, move what another page should own, or
  split.
- **A template, standard terms or a model contract is a starting position,** and the page says so.

**Done when** you can answer every question above from the rulings alone.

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
7. **Stories use the [story form](story-form.md):** seven required fields
   (whether it happened, where it came from, the evidence class, whose view, the outcome, who is
   named, the subjects), the label in a line under the title, and a constructed story never used
   as evidence.
8. **If the knowledge is mostly requirements,** give each requirement page a label for its kind and
   say in its body what the requirement is for, so that an alternative is judged against the
   purpose and not the wording. The second example uses design, performance, special process,
   quality system, legal status and mixed. Participants in a market are never asked to set it.

**Done when** the page types have held for a dozen pages without a new one being needed, and the
first tasks from the charter have pages.

**Stops for the sponsor:** the page types, and the share default for each.

**From the worked example.** Nine scenarios on day 1; 24 shared by day 3, each labelled a
fictional composite.

---

## Stage 4 · Research in batches

**State: proven in two wikis.** This is where the time goes.

**Mission.** Grow the corpus through one loop, and fill the path register as you go.

```mermaid
flowchart LR
  Q[A question or a gap] --> N[Intake note] --> D[Sponsor's numbered decisions]
  D --> I[Ingest] --> V[Validate] --> L[Lint] --> Q
```

**Start with the contract.** For a market wiki, make the first scan a search for the standard or
model contract for this kind of deal (owner, 2026-12-19; tried once, late, on a wiki of Canadian
farm exports). A contract lists most of what can affect such a deal, clause by clause.

- **Where to look:** the trade's own association, its trade rules, model contracts from public
  bodies, large buyers' published purchase terms, and arbitration decisions. If none exists, record
  that: it is a sign of a thin market.
- **Read the publisher's terms first.** A contract that opens freely may not be free to use. One
  publisher of grain contracts bars their use on electronic trading platforms without written
  permission. Describe clauses in the wiki's own words, with short quotations.
- **Make one table from it,** clause by clause: what the clause settles, what applies if the
  parties say nothing, and what it leaves open.
- **Plan from the table.** Each clause is a candidate page. Each silence is a candidate protection
  page (track R). The blanks the parties fill in are the terms a deal must record (stage 8).
- **What it will not give:** what people do in practice, which needs someone in the trade; how
  parties find and trust each other; and the rules that bind the marketplace itself, which are in
  statutes. A standard form is also written for the established trade, sometimes by one side.

**The loop.**

1. **Name the batch.** One topic, one letter and number. The worked example ran about 45 (for
   example Y2, "the driver's licence and getting to work").
2. **Research into an intake note** with [`/deeperpoint-wiki:scan`](../../plugins/deeperpoint-wiki/skills/scan/SKILL.md): a
   research agent writes the note from a brief, and a second agent, given the note and not the first
   agent's reasoning, re-fetches every source and checks every quotation word for word. The note
   lives in `intake/`, never under `wiki/`. No page may cite an intake note. A good note contains:
   - a status line saying it is not ingested;
   - each source with its **read depth** (in full, one page, abstract, search result, blocked);
   - exact quotations, checked against the downloaded text;
   - discrepancies recorded, not resolved;
   - **what was not found;**
   - a proposed ingest plan, marked unapproved;
   - recommendations for the sponsor, each a numbered decision.

   **What the second example added to the brief,** each after a failure: quotations are taken from
   the raw text, never from a tool that summarises the page; at most sixteen documents in a scan; a
   site's refusal is never worked around; no redline, draft or proof copy is quoted (a struck-out
   passage once passed the check and was caught only at ingest); every notice on a document is
   recorded in its own words; the note says what kind of copy was read. Evidence against the
   sponsor's view is searched for as hard as evidence for it.
3. **The sponsor decides.** Record each decision with an identifier (the worked example used forms
   like Y2-D1). Material that fails a decision is held with a note saying why, not deleted.
4. **Ingest** the approved plan: source pages first, then the pages that cite them, then the index
   and the log. Re-fetch each original as raw text; the note is not a source. Agents writing pages
   in parallel get disjoint sets of new files and a scratch folder each; sentences on existing pages
   are added afterwards, in one pass, by whoever reconciles them.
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

**From the second example.** Nine scans over two days, 943 quotations checked, none wrong; the wiki
grew from 59 to 137 pages, and the sponsor accepted the growth.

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
   refuse, and **citations**: every line anchor falls inside its page, and every heading anchor
   names a real heading. The engine's validator confirms only that a cited page exists. In the
   second example, 118 of 152 line citations on older pages were found pointing at the wrong lines.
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

**From the second example.** A lint after the wiki doubled in a day found contradictions made by
ingest, the same fact on up to five pages, and the wiki's own lint prompt out of date. Review the
lint prompt whenever the configuration gains a rule. Page count proved the wrong measure of load;
the length of concept pages is the right one.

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

**State: built once, not yet in use.** The job-matching twin pins its general wiki's export, shows
the pin on an admin page and rebuilds its reference library at it; the upgrade of its running demo
was rehearsed on a copy of the server's layout. No pin has yet been advanced at a milestone, and
the work is not yet merged. The market wiki beside the pin is still unwritten (below).

**Mission.** The twin reads the wiki's shareable export at a named commit, never the working tree,
and moves to a newer commit only at a milestone, by an explicit decision. Between milestones the
wiki changes freely and the twin does not.

**Why a pin, not a feed.** The owner's ruling (2026-12-07): the wiki "is frozen and only advanced in
milestone events. I tend to think that is more reasonable than trying to make the updates
continuous, but it will require some sort of back-end management tool". A twin that tracked the
wiki continuously would change its answers under its testers, between one session and the next.

**Steps.**

1. **Pin by the repository itself.** The export becomes a git submodule of the twin at the chosen
   commit. A lock file beside it records, for each source, the commit, the milestone's name, who
   decided it and when. The two must agree; a check says so.
2. **Name the milestone by hand.** A milestone is a decision, not a tag that appears: the person
   who advances writes its name. Tags on the export are read where the export writes them.
3. **Propose before advancing.** One command lists what a move would change: the pages added,
   changed and removed between the pinned commit and the candidate, which of them the twin cites,
   which schema values lose or gain their backing page, and which backend fields those values
   feed. It changes nothing.
4. **Advance by a reviewed change.** One command moves the submodule and the lock together and
   writes the provenance file's pinned block. It goes in as a pull request; CI repeats the check
   and refuses a lock and a submodule that disagree. The schema is not changed by a pin move: the
   proposal shows what to revise in it, and revising it is stage 8.
5. **Rebuild the running instance at the pin.** The reference library (and anything else built
   from the pages) is rebuilt from the pinned commit, and every chunk is stamped with the pin and
   the milestone. An admin page shows the pin, whether the running library is in step with it,
   and offers the rebuild with its cost; it does not move pins. A rebuild already running refuses
   a second.
6. **Rehearse the first upgrade.** A deployed twin that predates pinning needs it once: a backup,
   the pull, the submodule adopting the existing copy of the export, the rebuild, and the way back
   to the old code on the upgraded database. Rehearse it on a copy of the server's layout, not on
   a laptop's: the server's mounts differ.

**Done when** the check passes locally and in CI, the admin page shows the running library in step
with the pin, and every chunk carries the pin.

**Stops for the sponsor:** each advance (step 4), and the milestone's name.

**From the worked example.** The job-matching twin pins the general wiki's export at its milestone
M4 (a commit of 2026-11-13). Its library of 1,345 chunks rebuilt at the pin in 47 seconds, for
under a cent of embeddings. The rehearsal on a copy of the server's layout found two faults every
local test had missed, both from the server mounting the repository elsewhere than a laptop:
the admin page looked for the lock at the laptop's path, and the rebuild looked for its builder
beside the running code, which the container image does not carry.

**The market wiki beside the pin: not written.** Where the market draws on a general wiki, the
twin pins it and keeps its own market wiki beside the pin, built with stages 0 to 6 at a smaller
scale; what belongs in which is in the
[knowledge organization manual](knowledge-organization-manual.md), places 1 to 3. One instance
exists: the capacity-exchange twin pins the manufacturing wiki in `knowledge/PROVENANCE.md` and
keeps its market wiki, chartered and still empty, in `knowledge/local/` (a private repository). It
has not adopted the steps above. Whether a population built for the twin is pinned the same way is
open: the owner leans to "an explicit management decision" and is "open to other approaches".

## Stage 8 · Hand to the twin

**State: not written.** The intent: infer a starting schema from the wiki once and own it by hand
afterwards; report drift both ways on every wiki change; draw the synthetic population from the
wiki's figures; turn the path register's gate rows into the route records the matcher reads; have
someone from the domain check the population for plausibility. What the twin holds besides its
wikis (participant profiles, requests and deals, the vocabulary and gates, and the record of what
the marketplace learns) is set out in the knowledge organization manual, places 4 to 7. Until this
stage is written, see [`../../BUILDING-A-TWIN.md`](../../BUILDING-A-TWIN.md), stage 8.

---

## Track F · The front end, beside stages 0 to 8

**State: done by hand, in two twins.** Written on 2026-11-29 from the screens two twins built, not
from a template. The first, the capacity-exchange twin, has seven static screens in three files. The
second, a trades job-matching twin, went through three shapes in its first week and then about three
weeks of changes, each one logged. No standard stack or starting point is set (owner's ruling,
2026-11-29), and there is no template (owner's ruling, 2026-11-30): the generic seven-screen
template the Mode 1 admin manual describes (its gap M1-GAP-7) will not be built.

**The front end is one half of the market application layer** (owner's ruling, 2026-12-19). The
other half, where a market has one, is its own services:
[track R](#track-r--risk-handling-beside-stages-0-to-8).

**Mission.** Make the screens show this market: its people, its words, its look, and the anchor
story walking through them, without the front end deciding anything the engine should decide.

**Why it runs beside the wiki, not after it.** The screens are designed from the anchor story, which
exists at the end of stage I. Field labels and route cards need the frozen schema (stage 8), and the
walk needs the population, so the track starts early and joins the twin at stage 9. A front end
started at stage 9 is designed in a hurry, after every other decision has been taken.

**The seven screens are the same in every market**
([demo mode spec](../specs/demo-mode-spec.md)):
landing, role picker, profile, confidential dashboard, match report with the match story, deal
assembly and identity reveal, role switch. What changes is what each one says and shows. A twin may
add pages around them; the second twin has 22.

**Steps.**

1. **Write the walk** (after stage I). Turn the anchor story into a script: one short paragraph per
   screen, saying what the visitor sees and does, in the market's words, for a fixed pair of
   participants. Mark the screen on which each reason the market stays thin (stage I, step 1)
   becomes visible. In the second twin the strongest single screen was the match list's "blocked"
   tab, which shows an employer everyone their own rule drops, with the rule named. In the words of
   the review of its feature inventory: "It makes the invisible visible, which is the whole
   argument." Fix the pair: a walk that depends on which participant a random pick returns cannot
   be repeated.
2. **Settle the framing and the words** (the sponsor's). The title, the headline, the names of the
   two sides and the sample questions are the sponsor's decisions, and they change: about three
   weeks after its live demo first ran, the second twin was retitled and its headline made general
   by the owner. Write the copy in the market's words, never the engine's. A deal brief that shows
   `deal_context` or a raw rule string has leaked an engine code; the second twin's end-to-end test
   found both.
3. **Design the look.** Colour, type, icons and imagery, settled once for the market, best on a
   design canvas the sponsor can react to before any code is written. Give a colour one meaning and
   keep it: the second twin reserves amber for routes. Generated images are captioned as
   AI-generated, never stand as evidence of a participant's skill, and keep to the market's own
   rules on what may be shown. Motion, if any, is decoration, and stops when the viewer's system
   asks for reduced motion.
4. **Choose what to start from, and log the fork.** No standard is set, and none of these is a
   skeleton every twin must use. Three exist:
   - **the reference client,
     [`demo-ui/`](../../demo-ui/):** live, dependency-free, and works for any market because every
     screen reads the loaded configuration;
   - **the capacity-exchange twin's `frontend/`:** three files and about 300 lines, no build step,
     Mode 1, reading a committed cache over `file://`;
   - **the second twin's `demo/frontend/`:** a Next.js app copied from the engine's own
     demonstration of that market; live, with accounts, messages, deals and an admin desk.

   The second twin began from the first one's static screens, replaced them with a Next.js app on the
   same cache four days later, and the next day moved to the live demonstration app; its cache has
   had no display since. Whatever you start from, keep a log of every change, each marked
   **mechanism** (how the screens work) or **policy** (what this market says and shows), as the
   second twin's instrumentation log does. Those logs are the material for the recipe and its
   checks.

5. **Put the knowledge on screen** (after the schema is frozen, stage 8). Field and value names come
   from the schema through a generated file, not typed by hand, so a schema change cannot leave a
   screen stale. Routes appear where a gate would have refused, with their citation and what they
   still require. A route is shown as confirmed only once it has been checked against its source:
   the second twin's review found its one confirmed route resting on the wiki's quotation,
   "not independently verified". Ask answers name the pages behind them (knowledge organization
   manual, section 5). Figures on screen are computed from the data, never typed: the second twin's
   home-page counts were fixed text and would have gone stale the first time a route changed.
6. **Build the invariants in, not on.** Three hold on every screen, whatever the stack:
   - **The synthetic mark.** Every screen, and every document a visitor can download, says the
     people are synthetic, and the mark is stamped in one place that no screen can skip. The second
     twin removed its banner on request and restored it eight days later. Until the engine marks
     synthetic participants itself (roadmap item S0-1), the mark is the front end's job, and it is
     the first item checked at the release gate.
   - **Nothing identifying before mutual opt-in** (S0-2). That includes photos, and any set of
     fields by which a participant could be recognised: the second twin's review found that
     trade, province, years of experience and a profile photo together would let a worker's current
     employer pick them out.
   - **Demo or production, never both** (owner's ruling, 2026-11-15, in the second twin). In a demo
     no real person can sign up, upload a file or have their own words sent to a model; a visitor
     who tries to sign up is stepped into a synthetic participant instead.

   And one rule for the code: **no scoring or gating logic in the front end.** The server decides;
   a screen that disagrees with it is wrong. A market's own services (track R) may work out what is
   particular to the market, such as the amount due under a term both parties agreed. They never
   decide a match, a gate, consent or what a party may see.

7. **Give the audience a seat.** The people most likely to watch, usually the sponsor's own
   organisation, should see their own work on screen. After its review noticed that the likely
   audience had no role, the second twin's admin pages were reworded as the sponsoring programme's
   desk. Where one side is checked and the
   other is not, say why on the screen where it applies.
8. **Wire it to the twin's data and walk it** (after the population, stage 8, and the Mode 1 build
   or the live stack, stage 9). The walk from step 1 runs end to end, from both sides, on the twin's
   own data. Add a way to reset after a showing, so that one demonstration leaves no traces for the
   next.
9. **Test it in a browser, then have it read.** Drive every page in a real browser at a desktop
   width and a phone width (the second twin used 1366 and 390 pixels): no console errors, no failed
   requests, nothing overflowing. Then three readings, in this order:
   - **the sponsor's first look,** taken as findings: in the second twin, the owner's first review
     ("entry is confusing") became a "Start here" box on the home page;
   - **a review against the market's thesis,** by someone who did not build the screens: for each
     reason the market stays thin, is the demo strong, partial or weak on it? The second twin's
     review found it "strong on the third,
     partial on the second and weak on the first", and judged it "ready for guided showings ... not
     ready to be left with an outside audience" because of four blockers, none of them a feature
     problem;
   - **the domain reviewer,** for anything the screens say about people.

**Done when** the walk runs from both sides on the twin's own data, every reason the market stays
thin is visible on some screen, every screen and download carries the synthetic mark, nothing
identifying shows before opt-in, and the release gate in the Mode 1 admin manual passes.

**Stops for the sponsor:** the walk; the framing and the title; the look; the first look at the
running screens.

**Not written:** tested steps for turning a twin's demonstration screens into an installation's. The
[installation outline](#installation--a-marketplace-for-real-participants) lists what they have to add.

---

## Track R · Risk handling, beside stages 0 to 8

**State: outline; step 2 tried once.** Written on 2026-12-19 from one worked example on paper, a
container of farm produce sold months before it ships (owner's rulings, 2026-12-19). Three protection pages
have since been written for that market from public sources, and the form was revised from them. No
practitioner has read them, and no market has built services of its own.

**Mission.** See that a deal two parties have agreed is not abandoned because something outside it
may move before it is carried out: an exchange rate, an input price, a freight rate, a tariff, a
rule, the value of an asset.

**Why it is a track of its own.** Risk handling cannot be built once for every market. The figures
that matter, the protections a trade accepts and the providers who serve it are particular to each.
Most of what a market needs, though, is knowledge of its own customs, and that belongs in its wiki,
where the tools can use it. Only what has to act on one deal is built for the market. DeeperPoint's
tools forecast nothing, hold no money, set no rate and carry out no term.

**Where each part goes.**

| | The wiki | The deal | The market application layer |
|---|---|---|---|
| True with no deal on the table? | Customs, protections, who carries which risk, providers | The values these parties agreed | |
| Sourced, reviewed, true for months? | "This published rate is the accepted reference" | | Today's rate; the duty in force this morning |
| Knowledge, or must it run exactly? | A clause described in words, with an example | The clause as agreed | The arithmetic, the reading, the notice |
| A fact of the trade, or a choice? | A fact of the trade | The parties' choice | The sponsor's defaults |

**Steps.**

1. **Name the risks that bind** (after stage I). Read the trade's standard contract first, if it
   has one (stage 4): what it leaves open is where to look. Ask the sponsor which outside movements have
   stopped deals that were otherwise agreed, and at what size they start to matter. A market may
   have none. If so, record that in the charter, and the track ends here.
2. **Write a protection page for each** (stage 4), in the
   [protection page form](protection-page-form.md): who carries the risk by
   custom, what follows if the contract is silent, which protections exist, what each needs and where
   it stops working, the reference figure, customary sizes, history, the question to raise and the
   providers. Research each as a scan. Expect the custom and the customary sizes to come from someone
   in the trade: public documents gave almost none of either on the first three pages. The page says that
   a protection exists and when it is customary. It never says that two parties should adopt it.
3. **Write the page on regulated services.** Holding money, setting a rate and arranging cover are
   licensed activities in most places. The sponsor needs to know where the line is before deciding
   the next step.
4. **Decide how far the marketplace goes** (the sponsor's decision). There are four levels, and a
   market may stop at any of them.

   | Level | What is added | Built in |
   |---|---|---|
   | 1. Wiki only | The protection pages. The risks are raised while a deal is assembled, and the terms the parties agree are recorded in the Deal Brief in words. The parties and their advisers do the rest | The wiki and the tools |
   | 2. Calculator and reader | An agreed term worked out from a reading of its reference figure | The market application layer |
   | 3. Watching, notices and replay | Readings through the life of the deal; both sides told when a band or a limit is crossed; a term run against past years | The market application layer |
   | 4. Provider connections | What a bank, an insurer or a carrier needs, in the form each asks for | The market application layer, with licensed providers |

   Level 1 needs no code written for the market. Go further only when the market shows it is wanted.
5. **Give an agreed term the same eight fields, whatever the risk** (stage 8): the risk named, the
   reference, the base value, the band with no adjustment, the sharing rule outside the band, the
   limit and exit, the reading date, and who reads it. A term that is raised and declined is
   recorded as declined. Until the marketplace engine raises these questions itself, name the term
   among the fields the deal's instrument requires, so that no Deal Brief is finished without it.
6. **If the market goes past level 1, build its services to these rules.**
   - Arithmetic that parties rely on is ordinary code, never the output of a language model. AI
     explains a term, drafts, reads a document and flags a possible change for a person to confirm.
   - A service reads the deal through the engine and never overrides the engine on a match, a gate,
     consent or what a party may see.
   - Every reading is stored with its source and its date.
   - The marketplace holds no money and sets no rate. A licensed provider does that.
   - A term works from a figure published or documented on a named day and a formula agreed in
     advance. A forecast, if one is shown at all, is labelled as one and is no part of any term.
     The history on the protection page does the work a forecast would be asked to do.
7. **Show it in the twin.** Add the question to the walk (track F, step 1), on the deal assembly
   screen. If the replay of level 3 is built, a sponsor can watch a term run against a past year's
   real figures, on a screen that says the participants are invented and the run is a simulation.

**Done when** (proposed) every outside risk the sponsor named has a protection page or a recorded
decision that it needs none, the sponsor has chosen a level, and the walk shows the question being
raised and answered.

**Stops for the sponsor:** which risks bind; what the custom is; how far the marketplace goes;
which providers are named.

**Not written:** tested steps for any of it. The marketplace engine does not yet raise questions
from protection pages, and its wiki export does not yet carry the page type.

---

## Stage 9 · Assemble and deploy

**State: not written.** Until it is, the Mode 1 and Mode 2 admin manuals govern this stage. They
are not yet published and will follow once corrected; check anything you build against the running
engine. The screens come from track F; this stage puts them together with the cache or the live
stack. The suite's rule has been Mode 1 first; the second twin's front end moved to the live
application in its first week (track F, step 4), so whether Mode 1 stays the first release of every
twin is open. At twin grade the knowledge may hold unconfirmed items, visibly marked; a sponsor who
takes the twin into production sets its own rules for every place it takes over (knowledge
organization manual, section 7).

---

## Stage E · Experiment and refine

**State: outline, not tried.** The developers of the first two twins have written tests of the code.
Whether the matches, stories and screens make business sense has not been tested, and cannot be
settled until a sponsor weighs in.

**Mission.** Use the running twin to try design choices, before it is shown widely and before a real
participant depends on it. DeeperPoint supplies the tools and this recipe. The sponsor decides which
questions matter, what is good enough, and whether to go ahead.

**Before you start.** A running twin (stage 9), a sponsor with time to give, and one or two people who
know the trade.

**What to vary.**

- **The wiki:** alternative routes, model contracts, etiquette and culture. Add one kind of material
  at a time, and try taking some out.
- **The invented participants:** more fields, fewer fields, untidy profiles, people who withdraw,
  larger and smaller populations. A real person must later answer every field you add.
- **The market application layer:** screens, wording, the order of steps, match stories, and services
  around the deal such as payment. A service starts as a stand-in that moves no money.
- **The rules and the AI model:** who is matched, who is dropped, and at what cost.

**Steps.**

1. **Write the questions.** The sponsor lists what they would have to believe before going ahead, and
   what would change their mind.
2. **Have pairs judged first.** Someone who knows the trade marks a set of pairs good, poor, or good
   but easy to miss, before seeing any result. Hold some back from the tuning.
3. **Change one thing,** keep the earlier version, and compare the two on the same participants.
4. **Repeat the run,** because AI output varies.
5. **Look for harm:** a better average may drop a group of people.
6. **Record** what changed, what happened, what it does not show, and what the sponsor decided.
7. **Show it to a few people whose market it is.** They may look on, or act through an invented
   participant. They never join as themselves or enter their own details.

**Order.** Work with a small population you can discard until the wiki and the profile fields are
settled. Changing a field after the full population is generated is costly.

**What it cannot tell you.** The wiki informs the invented participants, AI writes them and AI matches
them, so a better match shows that the software used a detail. It is not evidence that real people
would supply it, join, pay or close deals.

**Time and cost.** Not measured. The 100 to 200 hours estimated for a twin cover building it and
exclude this stage.

**Done when** (proposed) the sponsor's questions are answered or marked as ones only real people can
answer, and the sponsor has recorded a decision. Deciding to stop is a good result.

**Stops for the sponsor:** the questions; what is good enough; who sees the twin; whether to go ahead,
change the design or stop.

**Not written:** a menu of worked experiments, a tool for comparing two versions side by side, a
session guide, and the form of the decision record.

---

## Installation · a marketplace for real participants

**State: outline, not tried.** No installation has been built. What follows is drawn from the rules
every twin keeps, the [knowledge organization manual](knowledge-organization-manual.md), section 7,
and the [developer notices](../../notices/). Treat each line as a question to settle for your market.

**Mission.** A marketplace that real participants use, run by a sponsor who answers for it.

**Before you start.** A sponsor has agreed to run the installation and pay for it. The recommended
way in is through a twin that people whose market it is have seen.

**Without a twin.** A sponsor may go straight to an installation. It is not recommended, though it may
be reasonable for a small, contained community. The invented population and the twin's deployment fall
away; the wiki, the vocabulary and schema, the routes and the front end are still needed. The matching,
the screens and the rules then meet real people untried, so before opening, walk the anchor story from
both sides with test entries on a separate instance, and keep those entries out of the installation.

**What differs from a twin.** With no twin, read the last column as the requirement.

| | Twin | Installation |
|---|---|---|
| Participants | Invented and marked | Real. No invented participant is loaded, and the two are never mixed |
| Knowledge | May hold unconfirmed items, visibly marked | The sponsor sets its own rules for every place it takes over |
| Engine | Demonstration mode on | `DEMO_MODE=off`, which refuses persona log-in and the demonstration's mirrored agreement |
| Screens | Walk the anchor story | Serve daily use by people nobody is guiding |
| Records | No real person's information | Personal and commercial information to protect, keep and delete |

**Steps, in general terms.**

1. **Write down who answers for what:** who runs it, who may see what, who handles a complaint, and
   how it would be closed.
2. **Raise the knowledge.** Go through the pages and routes marked unconfirmed, and decide which of
   them the installation may act on.
3. **Settle the vocabulary and schema.** They are costly to change once real data is in.
4. **Set up the engine with no participants,** with the reference library loaded from the wiki.
5. **Build the front end:** the screens of [track F](#track-f--the-front-end-beside-stages-0-to-8),
   or the twin's if you built one, adding:
   - sign-up, sign-in and account recovery;
   - consent at each step of disclosure;
   - a privacy notice, and how a person's information is kept, exported and deleted;
   - uploads, and telling a participant when their words or documents go to a model;
   - accessibility, and the languages participants use;
   - screens for the operator: review, suspension, complaints;
   - the market's own services, where the sponsor has chosen any
     ([track R](#track-r--risk-handling-beside-stages-0-to-8), levels 2 to 4);
   - the handoff of the Deal Brief to each party's own professionals. Contracts, payments and
     services are the sponsor's own.
6. **Keep the rules.** The screens decide no match and no gate. Nothing identifying shows before both
   sides opt in. An invented story is never evidence. A route is shown as existing, never as a person
   qualifying.
7. **Close the known gaps before a real person arrives.** On 2026-12-18 most of the engine's
   participant paths still did not filter invented material, and the seal that hides a
   counterparty's fields until opt-in did not cover every path
   ([front-end developer reference](frontend-dev-reference.md), section 4). Ask the developers which
   gaps are still open before you admit anyone.
8. **Have it reviewed** for security and privacy by someone who did not build it, have a lawyer read
   the terms, and open first to a small invited group.

**Done when** (proposed) real participants can join, be matched and reach a Deal Brief without the
builder's help, and the sponsor has accepted in writing each gap still open.

**Stops for the sponsor:** whether to run it at all; whether to build a twin first; the terms; who is admitted; what knowledge it
may act on.

**Not written:** tested steps, hours and cost, and how an installation is run after it opens.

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
| Ask is tied to one wiki | Ask | The engine separated from the content, after testers have used the first one |
| The log is not mined | Ask | The script that turns unanswered questions into intake items |
| The starting-schema step is untried on a wiki | 8 | CommonContext's `build_from_inputs.py` proposes a domain schema from curated documents. Neither twin has run it on wiki pages; both schemas were written by hand. Wanted: a tested run on a wiki export, with the result edited by a person |
| Drift is reported one way only | 8 | Wiki terms the schema lacks, alongside schema values no page backs |
| No curator's view | 4 to 7 | A read-only view of intake, held material and publish history for a non-developer |
| The idea-stage tools are not public | I | The marketmap teardown and the catalog published, or a public substitute named |
| The validator does not check citations | 6 | Line and heading anchors checked by the engine's validator; whether the cited lines support the sentence stays a lint question |
| No method for a market wiki | 7 | A market wiki built beside a pinned general wiki, and the steps written from it |
| No guide for configuration or population | 8 | Written from the first twin that goes through them |
| No assembly steps an agent can follow | 8, 9, F | Stages 8 and 9 written so that an agent can assemble a twin from them, with no template to copy |
| Stage 7 has not yet advanced a pin | 7 | The first advance at a milestone, and a second twin adopting the steps |
| The invariants are checked by eye | F | A browser test that walks the fixed pair from both sides and fails on a screen without the synthetic mark, or with an identifying field before opt-in; further checks that the front end does no scoring or gating, and that invented material is never shown as evidence |
| The protection pages are written from documents alone | R | The first three, for one farm export, read by someone in the trade who can say who carries each risk by custom and at what size |
| The engine does not raise risk questions | R | Protection pages loaded as records, their questions put to both parties during deal assembly, and agreed or declined terms printed in the Deal Brief |
| No market has services of its own | R | A first calculator and reader for one agreed term, built to the rules of track R, step 6 |
| No experiment on a twin has been run with a sponsor | E | A worked experiment: the question, the judged pairs, the comparison and the decision |
| The installation is only an outline | Installation | Written from the first twin a sponsor takes into an installation, screens included |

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
5. **Every change is recorded,** with the critique or ruling that caused it in its own words, in a
   revision log the maintainers keep; the commit that makes the change says what moved.

## See also

- [`../../BUILDING-A-TWIN.md`](../../BUILDING-A-TWIN.md) — the index of the suite, with every document's state
- [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) — the sponsor's companion: what only the sponsor can do
- [`knowledge-organization-manual.md`](knowledge-organization-manual.md) — where each kind of knowledge lives, and what may flow between the places
- [`../reference/twin-build-estimate.md`](../reference/twin-build-estimate.md) — scope, skills, hours and a schedule, keyed to these stages
- [`story-form.md`](story-form.md) — how a wiki writes its stories, real or constructed
- [`protection-page-form.md`](protection-page-form.md) — the form of a protection page (track R)
- [`../../plugins/deeperpoint-wiki/README.md`](../../plugins/deeperpoint-wiki/README.md) — the wiki engine: charter, scan, ingest, lint and query
- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the method for gates, which the path register generalizes
- [`../specs/demo-mode-spec.md`](../specs/demo-mode-spec.md) — the seven screens, and what Mode 1 and Mode 2 are
- [`frontend-dev-reference.md`](frontend-dev-reference.md) — the screen-to-call map and the invariants a front end can break (track F)

The worked examples' own documents (the first one's curator tutorial for the stage 4 loop and the
design of the first Ask; the second one's charter, rulings and intake notes; the two twins' front
ends, the second twin's instrumentation log and the review of its feature inventory) belong to
private repositories and are not published.
