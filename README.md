<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge

**The map and the method for building a marketplace in a thin market.**

A thin market is one where willing buyers and willing sellers exist, a deal would benefit both, and
the deal does not happen. DeeperPoint's mission is to develop a toolkit that can help organizations
unlock many-to-many thin markets between organizations, at commercially viable scale.

This repository holds the recipe for building one: the procedure, stage by stage, from an idea for a
market to a working digital twin of it, with every guide and specification the procedure uses. It
also holds the small wiki engine, because the first thing every build makes is the market's
knowledge. The three marketplace engines live in their own repositories.

> **Work in progress.** The recipe is published while it is still being written. Its stages are
> being tried on real builds and will be updated as the details are settled, so expect the documents
> to change. Every stage says how far it has got, and stages 7 to 9 are not written yet. Where a
> document failed you, say so in an issue on this repository.

---

## The recipe, start to finish

```mermaid
flowchart LR
  SI[I Idea] --> S0[0 Charter] --> S1[1 to 6 The wiki]
  S1 --> S7[7 Pin the export] --> S8[8 Hand to the twin] --> S9[9 Assemble and deploy]
  SI --> F[F Front end, beside 0 to 8] --> S9
  S1 -.-> A("Ask · optional")
  A -. questions the wiki could not answer .-> S1
```

**Where to start.**

- **A sponsor** who knows a market: the [sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md),
  the half of the work only you can do.
- **A developer** standing a market up: the [build recipe](framework/manuals/wiki-to-twin-recipe.md),
  the procedure, stage by stage.
- **Either, for every document in the order the work happens:** [`BUILDING-A-TWIN.md`](BUILDING-A-TWIN.md),
  the index of the suite.
- **Planning a build:** the [estimating guide](framework/reference/twin-build-estimate.md), which turns
  a market's answers into scope, skills, hours and a schedule.
- **New to thin markets:** the [overview](docs/overview/index.html).

**The stages.** Each names who does it, how far it has got, and what to read.

1. **I · Idea.** Decide whether an idea is worth a twin: the idea in a paragraph, an optional
   marketmap, the anchor story the demo must not fail, where the knowledge will live, and whether it
   is a twin or a production marketplace. *Sponsor, with a developer. Done by hand.*
   Read: [recipe, stage I](framework/manuals/wiki-to-twin-recipe.md#stage-i--idea); the
   [knowledge organization manual](framework/manuals/knowledge-organization-manual.md), section 3;
   the intake form, [`topic_descriptor.yaml`](verticals/_template/topic_descriptor.yaml).
2. **0 · Charter.** One page saying what the wiki is for, and the sponsor's rulings in their own
   words, got by interview. *Sponsor and developer. Proven once.*
   Read: [recipe, stage 0](framework/manuals/wiki-to-twin-recipe.md#stage-0--charter). Tool:
   `/deeperpoint-wiki:charter` (draft).
3. **1 to 6 · The wiki.** Stand it up, set its rules, seed it, research it one topic at a time with
   every quotation checked, publish a read-only copy, and close the review. *Developer, with the
   sponsor deciding each research note. Stages 2 and 4 proven in two wikis, the others once.*
   Read: [recipe, stages 1 to 6](framework/manuals/wiki-to-twin-recipe.md#stage-1--stand-up); the
   [story form](framework/manuals/story-form.md); the
   [sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md);
   [alternative route acquisition](framework/process/alternative-route-acquisition.md). Tools:
   `/deeperpoint-wiki:scan` (draft), `:ingest`, `:lint`, `:query`.
4. **F · The front end, beside stages 0 to 8.** The seven screens in the market's own words and
   look, scripted from the anchor story and tested against it. *Developer and sponsor. Done by hand,
   in two twins; no reusable template yet.*
   Read: [recipe, track F](framework/manuals/wiki-to-twin-recipe.md#track-f--the-front-end-beside-stages-0-to-8);
   the [demo mode spec](framework/specs/demo-mode-spec.md); the
   [front-end developer reference](framework/manuals/frontend-dev-reference.md); the reference
   client, [`demo-ui/`](demo-ui/).
5. **7 · Pin the export.** The twin reads a named version of the wiki and keeps its own market wiki
   beside it. *Developer. Not written.*
   Read: [recipe, stage 7](framework/manuals/wiki-to-twin-recipe.md#stage-7--pin-the-export); the
   knowledge organization manual, places 1 to 3.
6. **8 · Hand to the twin.** Configuration, vocabulary and gates, which freeze here; the synthetic
   population; a plausibility check by someone from the domain. *Sponsor and developer. Not
   written.*
   Read: [recipe, stage 8](framework/manuals/wiki-to-twin-recipe.md#stage-8--hand-to-the-twin); the
   [common metadata guide](framework/manuals/common-metadata-guide.md); the
   [integration contracts](framework/integration-contracts/); the knowledge organization manual,
   places 4 to 6.
7. **9 · Assemble and deploy.** The static demo (Mode 1) and the live one (Mode 2). *Operator and
   developer. Not written; two administration manuals for it are being corrected before they are
   published.*
   Read: [recipe, stage 9](framework/manuals/wiki-to-twin-recipe.md#stage-9--assemble-and-deploy);
   [deployment requirements](framework/reference/deployment-requirements.md); the
   [story progression system](framework/specs/story-progression-system.md).
8. **Ask, beside the path.** A question page over the wiki; what it cannot answer becomes the next
   research. Optional. *Built over one wiki, not yet measured.*
   Read: [recipe, Ask](framework/manuals/wiki-to-twin-recipe.md#ask--optional-beside-the-path).

Every document, with its state, is in the [index of the suite](BUILDING-A-TWIN.md) and the
generated [framework index](framework/README.md).

---

## The idea behind it

A market is built in one direction, and it starts with what the market knows.

```mermaid
flowchart LR
  W["1 · The wiki<br/>a market's knowledge,<br/>sourced and reviewed"] --> T["2 · The twin<br/>the engine, configured,<br/>with synthetic participants"]
  T --> M["3 · The marketplace<br/>real participants<br/>and a sponsor"]
  T -. "values and requirements no page backs" .-> W
  M -. "blocked matches, unanswered questions" .-> W
  W -- "answers, with citations" --> A("Ask · optional<br/>people put questions<br/>to the wiki")
  A -. "questions it could not answer" .-> W
  A -. "can also be offered inside" .-> T
  A -. "can also be offered inside" .-> M
```

1. **The wiki.** The engine is generic; the knowledge is not. What a certificate means in one trade,
   which requirement has a lawful alternative, how the two sides describe the same thing in
   different words: only people in the market know these. That knowledge is kept as a wiki of
   plain-text pages, each tied to its sources, drafted with an AI model and ruled on by a person.
   A market usually draws on a general wiki for its field and keeps a smaller wiki of its own; the
   [knowledge organization manual](framework/manuals/knowledge-organization-manual.md) says what
   goes where.
2. **The twin.** The marketplace engine configured for the market and filled with synthetic, marked
   participants, so a sponsor can watch the market behave before any real person joins.
3. **The marketplace.** The twin with real participants and a sponsor. Synthetic profiles never
   enter it. The wiki stays, and keeping it current is the sponsor's standing job.

**Ask, beside the path.** A question page over the wiki lets a sponsor, a tester or anyone who needs
to be informed ask it. The answers come only from the wiki, with citations, and what it cannot
answer becomes the next research. It is valuable and it is optional: a twin and a marketplace can
be built without it. It can be offered for a time as an early check on the wiki, or kept as a
service in its own right, and the same service can also be offered inside the twin and the
marketplace.

**More than one way through.** Most tasks a participant must get through have more than one way
through them, and the people a thin market fails are often the ones who know only the obvious way.
A requirement written as "certificate required" can silently refuse people who could lawfully be
hired another way. So the wiki records, for each task, the ways through it: who grants each, what
it confers, what it still requires. It says a path exists. It never says a person qualifies.

---

## The toolkit, part by part

| Part | What it does | Where |
|---|---|---|
| **Intervention matrix** | Names the fourteen challenges that keep a market thin and the seven AI interventions that answer them | [deeperpoint.com](https://deeperpoint.com/intervention-matrix.html) |
| **Opportunity catalog** | Prospective thin markets, each read through the matrix | [deeperpoint.com](https://deeperpoint.com/catalog/index.html) |
| **MarketMap engine** | Diagnoses one company or venture against the matrix | [Examples](https://deeperpoint.com/marketmaps.html). The code is not public |
| **Wiki engine** | Builds and keeps a market's wiki: the charter interview and research scans (both drafts), ingest, lint and query, a validator, one configuration file per wiki | [`plugins/deeperpoint-wiki/`](plugins/deeperpoint-wiki/README.md) in this repository, MIT. Installed as a Claude Code plugin from this repository |
| **Question page** | Lets people ask a wiki, with answers made only from its shared pages | Built over one wiki. Not yet separable from it, and not yet public |
| **CommonContext** | Turns curated documents, wiki pages among them, into a marketplace's reference library, and can propose a domain schema | [DeeperPoint/CommonContext](https://github.com/DeeperPoint/CommonContext), MIT |
| **ClientSynth** | Generates synthetic, marked populations so a market can be exercised before real participants arrive | [DeeperPoint/ClientSynth](https://github.com/DeeperPoint/ClientSynth), Apache 2.0 with one condition: synthetic and real participants are never mixed |
| **Cosolvent** | The marketplace engine: matching, confidential intermediation, input translation, the Content Match Story and the Deal Brief | [DeeperPoint/Cosolvent](https://github.com/DeeperPoint/Cosolvent), MIT |
| **MarketForge** | The recipe that joins the parts | This repository |

The first three diagnose. The wiki engine and the question page hold a market's knowledge and let
people ask it. CommonContext, ClientSynth and Cosolvent build the twin and the marketplace on that
knowledge. MarketForge is the order in which it is all done.

**Installation, configuration, APIs and feature lists are in each engine's own README.** This
repository does not repeat them.

---

## Where it stands

Said plainly, because a guide that claims more than it has earned is worse than none.

- **The wiki method** (charter, rules, research in batches, publishing, review): done in two wikis.
  The charter and scan skills have been used on one of them.
- **Ask:** built over one wiki. That testers' questions improve the wiki is the design; the evidence
  is not in yet.
- **Alternative paths:** written into wiki pages as sourced prose. Nothing counts them yet.
- **The twin:** two twins have been built, a manufacturing capacity exchange and a job-matching
  market. Both schemas were written by hand; the wiki backs and checks them.
- **The front end:** a method written from those two twins' screens, which were built in different
  ways. The reusable seven-screen template is not built.
- **The written procedure:** the recipe covers the idea, the wiki, the front end and Ask. Its twin
  half (stages 7 to 9) is not yet written, and three older guides for that half (the Mode 1 and
  Mode 2 administration manuals and the Mode 2 gap list) are being corrected before they are
  published here.
- **A sponsored marketplace:** none yet. That stage is a design, not a result.

---

## Where help is wanted

Each of these is small enough for one person to pick up. The full list, stage by stage, is at the
end of the [recipe](framework/manuals/wiki-to-twin-recipe.md#where-help-is-wanted).

- **A starter kit for a new wiki.** The folder layout, the configuration and a skeleton of rules, created by one command.
- **A status view for research notes.** Structured headers on notes waiting for a decision, and a script that lists what is waiting on the sponsor.
- **The guarded export, packaged.** The step that publishes only pages marked as shareable, and stops if one would carry something that must not leave, made reusable for any wiki.
- **A count of the ways through.** A check that reads the paths recorded for each task and reports which have only one, or none found.
- **A citation check in the validator.** Line and heading anchors checked by the engine, not by a separate script.
- **The question page, separated from its first wiki.** So that it can be put over any wiki.
- **Mining the question log.** Turning the questions a wiki could not answer into the next research items.
- **A tested schema proposal.** CommonContext can propose a domain schema from documents. It has not yet been run on a wiki's pages.
- **A two-way drift report.** Terms the wiki uses that the schema lacks, and schema values no wiki page backs.
- **The seven-screen template.** The screens with everything market-specific held in design tokens, copy files and the data contract, extracted from the two twins.
- **A browser test for the front end's rules.** One that walks a fixed pair of participants and fails on a screen without the synthetic mark, or with an identifying field shown before both sides agree.
- **A read-only curator's view.** What is waiting, what was held back and what each publish changed, for someone who is not a developer.

Open an issue here to discuss one before starting. Help that is not code is as welcome: knowledge of
a market, a market to test on, or a candid reading of a guide that says where it failed you. See
[deeperpoint.com/contribute.html](https://deeperpoint.com/contribute.html).

---

## How this repository is kept

```text
README.md                 this map, and the recipe in brief
BUILDING-A-TWIN.md        the index of the suite: every document, stage by stage, with its state
framework/
  manuals/                step-by-step guides (the recipe, the sponsor's guide, the knowledge
                          organization manual, the story form, others)
  specs/                  how the platform works
  process/                how work is decided: alternative routes, the design discipline
  reference/              what there is to decide for a market, what a host needs, the estimate
  integration-contracts/  the fixed interfaces between the three engines
verticals/_template/      the intake form and folder layout for a new market
demo-ui/                  a small reference front end for the engine
docs/overview/            an introduction for a first-time reader
plugins/deeperpoint-wiki/ the wiki engine, installed as a Claude Code plugin from this repository
automation/src/docs/      the tooling that keeps framework/ organised
```

- **Every document in `framework/` carries a label** (title, status, owner, date, summary) and sits
  in the folder its category names. [`framework/README.md`](framework/README.md) is generated from
  those labels; do not edit it by hand. See
  [`framework/manuals/framework-docs-guide.md`](framework/manuals/framework-docs-guide.md).
- **`status: draft` means what it says.** Most of the guides are drafts written from one or two
  builds. They are revised after each build, and each revision says what the previous one got wrong.
- **Three checks run on every pull request:** the index is current, links between documents
  resolve, and the publication guard (`automation/src/docs/guard.py`) finds no credential, address
  or private reference.
- **To propose a change,** open an issue first for anything larger than a correction. The passing
  grade for every guide here is the same: someone builds a working market from it without asking a
  question it did not anticipate. A place where a guide failed you is the most useful thing you can
  report.

Run the checks locally:

```bash
pip install pyyaml
python automation/src/docs/indexer.py --check
python automation/src/docs/linter.py
python automation/src/docs/guard.py
```

---

## Licence

The documents are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the
code in this repository is MIT. See [`LICENSE`](LICENSE). The engines are separate repositories
with their own licences, given in the table above.

DeeperPoint is a self-funded project with no investors and no board. More at
[deeperpoint.com](https://deeperpoint.com).
