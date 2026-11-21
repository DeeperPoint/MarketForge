<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge

**The map and the method for building a marketplace in a thin market.**

A thin market is one where willing buyers and willing sellers exist, a deal would benefit both, and
the deal does not happen. DeeperPoint's mission is to develop a toolkit that can help organizations
unlock many-to-many thin markets between organizations, at commercially viable scale.

This repository is the toolkit's design map. It says what the parts are, the order in which they are
used, how far each has got, and where to read the detail. The three marketplace engines live in
their own repositories; the one piece of the toolkit kept here is the small wiki engine, because
the first step of every build needs it.

---

## The path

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
| **Wiki engine** | Builds and keeps a market's wiki: ingest, lint and query tools, a validator, one configuration file per wiki | [`plugins/deeperpoint-wiki/`](plugins/deeperpoint-wiki/README.md) in this repository, MIT. Installed as a Claude Code plugin from this repository |
| **Question page** | Lets people ask a wiki, with answers made only from its shared pages | Built over one wiki. Not yet separable from it, and not yet public |
| **CommonContext** | Turns curated documents, wiki pages among them, into a marketplace's reference library, and can propose a domain schema | [DeeperPoint/CommonContext](https://github.com/DeeperPoint/CommonContext), MIT |
| **ClientSynth** | Generates synthetic, marked populations so a market can be exercised before real participants arrive | [DeeperPoint/ClientSynth](https://github.com/DeeperPoint/ClientSynth), Apache 2.0 with one condition: synthetic and real participants are never mixed |
| **Cosolvent** | The marketplace engine: matching, confidential intermediation, input translation, the Content Match Story and the Deal Brief | [DeeperPoint/Cosolvent](https://github.com/DeeperPoint/Cosolvent), MIT |
| **MarketForge** | The method that joins the parts | This repository |

The first three diagnose. The wiki engine and the question page hold a market's knowledge and let
people ask it. CommonContext, ClientSynth and Cosolvent build the twin and the marketplace on that
knowledge. MarketForge is the order in which it is all done.

**Installation, configuration, APIs and feature lists are in each engine's own README.** This
repository does not repeat them.

---

## Start here

| If you are | Read | For |
|---|---|---|
| **A sponsor** who knows a market | [`framework/manuals/sponsor-wiki-guide.md`](framework/manuals/sponsor-wiki-guide.md) | The half of the work only you can do: what to gather, how to judge it, how to know when you are ready |
| **A developer** standing a market up | [`framework/manuals/wiki-to-twin-recipe.md`](framework/manuals/wiki-to-twin-recipe.md) | The build procedure, stage by stage, starting with the wiki |
| **Either**, wanting the whole set | [`BUILDING-A-TWIN.md`](BUILDING-A-TWIN.md) and [`framework/README.md`](framework/README.md) | The reading path over the guides and specifications, and the index of every document |
| **New to thin markets** | [`docs/overview/index.html`](docs/overview/index.html) | What a thin market is and how the parts fit, written for someone who has never seen this |

---

## Where it stands

Said plainly, because a guide that claims more than it has earned is worse than none.

| | State |
|---|---|
| **The wiki method** (charter, rules, research in batches, publishing, review) | Done in one wiki. One example is a candidate method, not a proven one |
| **Ask** | Built over one wiki. That testers' questions improve the wiki is the design; the evidence is not in yet |
| **Alternative paths** | Written into wiki pages as sourced prose. Nothing counts them yet |
| **The twin** | Two twins have been built: a manufacturing capacity exchange and a job-matching market. Both schemas were written by hand; the wiki backs and checks them |
| **The written procedure** | The recipe covers the wiki and Ask. Its twin half is not yet written, and three older guides for that half (the Mode 1 and Mode 2 administration manuals and the Mode 2 gap list) are being corrected before they are published here |
| **A sponsored marketplace** | None yet. That stage is a design, not a result |

---

## Where help is wanted

Each of these is small enough for one person to pick up.

- **A starter kit for a new wiki.** The folder layout, the configuration and a skeleton of rules, created by one command.
- **A status view for research notes.** Structured headers on notes waiting for a decision, and a script that lists what is waiting on the sponsor.
- **The guarded export, packaged.** The step that publishes only pages marked as shareable, and stops if one would carry something that must not leave, made reusable for any wiki.
- **A count of the ways through.** A check that reads the paths recorded for each task and reports which have only one, or none found.
- **The question page, separated from its first wiki.** So that it can be put over any wiki.
- **Mining the question log.** Turning the questions a wiki could not answer into the next research items.
- **A tested schema proposal.** CommonContext can propose a domain schema from documents. It has not yet been run on a wiki's pages.
- **A two-way drift report.** Terms the wiki uses that the schema lacks, and schema values no wiki page backs.
- **A read-only curator's view.** What is waiting, what was held back and what each publish changed, for someone who is not a developer.

Open an issue here to discuss one before starting. Help that is not code is as welcome: knowledge of
a market, a market to test on, or a candid reading of a guide that says where it failed you. See
[deeperpoint.com/contribute.html](https://deeperpoint.com/contribute.html).

---

## How this repository is kept

```text
README.md                 this map
BUILDING-A-TWIN.md        the reading path over the guides
framework/
  manuals/                step-by-step guides (the recipe, the sponsor's guide, others)
  specs/                  how the platform works
  process/                how work is decided: alternative routes, the design discipline
  reference/              what there is to decide for a market, and what a host needs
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
- **`status: draft` means what it says.** Several guides are drafts written from one market's
  build. They are revised after each build, and each revision says what the previous one got wrong.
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
