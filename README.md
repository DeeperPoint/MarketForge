<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge

**From what a market knows to a working twin or installation: what to do, in what order, and why.**

A carpenter has years on site but no trade certificate. An employer needs exactly that skill, but the certificate filter drops the carpenter before anyone looks.

That is a **thin market**: willing buyers and willing sellers exist, a deal would benefit both, and
the deal does not happen. A **digital twin** of such a market is a working demonstration of a
marketplace, filled with invented participants who are marked as invented. An **installation** is the
marketplace that real participants use. A **sponsor** is the organization that wants the market to
exist, pays for the build and runs it. It may be a government or a non-profit providing a social
service, an association acting for its members, or a company that wants a platform for its other
services and products.

**MarketForge is a recipe for building a marketplace using AI as a key assembly and refinement tool.** It
serves for any new twin or installation. A developer with an AI coding
agent follows it, using DeeperPoint's tools where they fit and building on them the market's own
application layer: its screens, and any services particular to the market. This page is the starting point for anyone considering a build.

**Why a recipe, and not one product with settings?** A baker looking for a rare wheat and a work site looking for
a welder need different questions, different rules and different screens. One product for every such market would
have to foresee all of those differences, and we judge that it would fail in many or most real situations. So the
tools are shared, and each marketplace is assembled for its own market. AI helps write down what the market knows, put
the marketplace together, and improve it as the sponsor learns. People decide what the market needs and check the
results. Each marketplace therefore needs a capable developer, somebody who knows the trade, and its own upkeep.

> **What this is.** DeeperPoint is an open research and development initiative. Its founder is retired
> and pays for it himself. Nothing here is for sale: the recipe and the tools are free to take, under
> the open licences listed [below](#how-a-twin-or-installation-is-put-together). Building a
> marketplace with them takes a sponsor's own time and money: see the
> [estimating guide](framework/reference/twin-build-estimate.md).
>
> **How far it has got.** The design has been tested on paper and in demonstration marketplaces with
> invented participants, and one can be tried today. No marketplace with real participants has run,
> and no organization has agreed to sponsor one. DeeperPoint is looking for its first few sponsors, in different markets, to build with the tools and test the design.
> [Working with DeeperPoint](https://deeperpoint.com/working-together.html) says what carries no
> charge and what a sponsor takes on.

> **Work in progress.** The recipe is published while it is still being written. The wiki half has
> been done on real builds; the twin half is largely unwritten; for an installation there is an
> outline that nobody has followed. Every stage below says how far it has got and what is missing.
>
> **Checked 2026-11-30** against Cosolvent `b5d1c79`, ClientSynth `38d0d54` and CommonContext
> `81826cb`. What is said about the engines comes from reading their code; no full build was run for
> this page.

**Start here:** [why a twin](#why-a-twin) · [the journey](#the-journey) ·
[rules every twin keeps](#rules-every-twin-keeps) · [the parts](#how-a-twin-or-installation-is-put-together) ·
[where it stands](#where-it-stands)

---

## Why a twin

A thin market cannot be shown by describing it: its value is in the matching, the confidentiality
and the help that gets a deal done. And a real market cannot be opened just to prove the point,
because a market with no participants matches nobody. A twin gets around that. The population is
synthetic, the machinery is real, and a sponsor can walk through it.

```mermaid
flowchart LR
  W["1 · The wiki<br/>a market's knowledge,<br/>sourced and reviewed"] --> T["2 · The twin<br/>a marketplace built for this market,<br/>with invented participants"]
  T --> M["3 · The installation<br/>real participants<br/>and a sponsor"]
  T -. "values and requirements no page backs" .-> W
  M -. "blocked matches, unanswered questions" .-> W
```

The knowledge comes first. The engines are generic; what a certificate means in one trade, which
requirement has a lawful alternative, and how the two sides describe the same thing in different
words are known only by people in the market. The synthetic population is scaffolding: it comes
down before the first real participant is admitted. A sponsor may also go from the wiki straight to
an installation. That is not recommended, though it may be reasonable for a small, contained
community.

**What you need.**

- **A sponsor who knows the market.** The domain knowledge is the long pole, and only the sponsor
  can supply it.
- **A developer** with an AI coding agent, git and Python.
- **Someone from the domain** to check the result. A twin that looks plausible and is wrong is worse
  than none, because nobody on the build side can tell.
- **Time, estimated for your market:** the [estimating guide](framework/reference/twin-build-estimate.md), which covers a twin.

---

## The journey

| Stage | You finish with | Who | How far |
|---|---|---|---|
| [I · Idea](#i--idea) | The idea, an anchor story, a decision to build | Sponsor, developer | Done by hand |
| [0 · Charter](#0--charter) | What the wiki is for, and the sponsor's rulings | Sponsor, developer | Proven once |
| [1 to 6 · The wiki](#1-to-6--the-wiki) | A sourced, reviewed, published wiki | Developer; sponsor decides | Stages 2 and 4 proven in two wikis, the rest once |
| [7 · Fix the version](#7--fix-the-version) | One recorded version of the wiki for the twin; updating it is a deliberate step | Developer | Built once, not yet in use |
| [8 · Hand to the twin](#8--hand-to-the-twin) | Configuration, vocabulary, gates, population | Sponsor, developer | Not written |
| [F · Front end](#f--front-end-beside-stages-0-to-8), beside 0 to 8 | The screens, in the market's words | Developer, sponsor | Done by hand, in two twins |
| [R · Risk handling](#r--risk-handling-beside-stages-0-to-8), beside 0 to 8 | How the trade carries its outside risks, recorded; a decision on how far the marketplace goes | Sponsor, developer | Outline, not tried |
| [9 · Assemble and deploy](#9--assemble-and-deploy) | The running twin | Operator, developer | Not written |
| [E · Experiment and refine](#e--experiment-and-refine) | A design the sponsor has tried and changed; a decision to go ahead, change or stop | Sponsor, developer | Outline, not tried |
| [Installation](#installation) | A marketplace that real participants use | Sponsor, developer, operator | Outline, not tried |
| [Ask](#ask-optional), optional | A question page over the wiki | Developer, sponsor | Built, not yet measured |

The [build recipe](framework/manuals/wiki-to-twin-recipe.md) is the procedure for all of it. The
[index of the suite](BUILDING-A-TWIN.md) lists every document, with its state.

### I · Idea

- **What.** The idea in a paragraph; an anchor story of one match the market should make; where its
  knowledge will live; whether you are building a twin or an installation.
- **Why.** This is the cheapest place to stop. The anchor story is the demo's acceptance test.
- **How.** [Recipe, stage I](framework/manuals/wiki-to-twin-recipe.md#stage-i--idea) ·
  [knowledge organization manual](framework/manuals/knowledge-organization-manual.md), section 3 ·
  the intake form,
  [`topic_descriptor.yaml`](framework/reference/topic_descriptor.yaml).
- **Missing.** A repeatable tool. The tools used to test an idea are not public.

### 0 · Charter

- **What.** One page saying what the wiki serves, what it must know and who will ask it, and a log
  of the sponsor's decisions in their own words, got by interview.
- **Why.** The developer can run the mechanics but cannot make the judgments. The record is what
  makes the wiki defensible later.
- **How.** [Recipe, stage 0](framework/manuals/wiki-to-twin-recipe.md#stage-0--charter) ·
  `/deeperpoint-wiki:charter` (draft), in the
  [wiki engine](plugins/deeperpoint-wiki).
- **Missing.** A second build; it has been done on one wiki.

### 1 to 6 · The wiki

- **What.** Stand the wiki up, set its rules, seed it, research it one topic at a time with
  quotations checked, publish a read-only copy and close the review.
- **Why.** This is the expensive part and the part nobody can copy from another market. For each
  task a participant must get through, the wiki records the ways through it, so that a requirement
  with a lawful alternative does not silently refuse people. For a market wiki, the first search is
  for the trade's standard contract: its clauses name most of what can affect a deal, and they plan
  the pages ([recipe, stage 4](framework/manuals/wiki-to-twin-recipe.md#stage-4--research-in-batches)).
- **How.** [Recipe, stages 1 to 6](framework/manuals/wiki-to-twin-recipe.md#stage-1--stand-up) ·
  [sponsor wiki guide](framework/manuals/sponsor-wiki-guide.md) ·
  [knowledge organization manual](framework/manuals/knowledge-organization-manual.md) ·
  [story form](framework/manuals/story-form.md) ·
  [alternative route acquisition](framework/process/alternative-route-acquisition.md) ·
  `/deeperpoint-wiki:scan` (draft), `:ingest`, `:lint`, `:query`.
- **Missing.** A starter kit for a new wiki; the guarded export as a reusable step; a count of the
  recorded ways through; a citation check; a read-only view for someone who is not a developer.

### 7 · Fix the version

- **What.** The twin reads one recorded version of the wiki, and updating it is a deliberate step.
  Developers call this pinning. The twin also keeps a smaller wiki of its own market beside it.
- **Why.** A build has to be repeatable, and a twin should not change because the wiki did.
- **How.** [Recipe, stage 7](framework/manuals/wiki-to-twin-recipe.md#stage-7--pin-the-export) · knowledge organization manual, places 1 to 3.
- **Missing.** A first update made at a milestone, and a tested method for the twin's own market wiki.

### 8 · Hand to the twin

- **What.** The schema and vocabulary, the gates, the reference library, and a synthetic population
  that someone from the domain has checked.
- **Why.** This is the one-way door. See [what is expensive to change](#what-is-expensive-to-change).
- **How.** [Recipe, stage 8](framework/manuals/wiki-to-twin-recipe.md#stage-8--hand-to-the-twin) (the
  intent only) · [common metadata guide](framework/manuals/common-metadata-guide.md) ·
  [integration status](framework/integration-contracts/IMPLEMENTATION-STATUS.md) and
  [the contracts](framework/integration-contracts) ·
  [what there is to decide for a market](framework/reference/market-variables.md) ·
  [deal framework taxonomy](framework/specs/deal-framework-taxonomy.md) ·
  in Cosolvent, `provision-twin` and its
  [operations runbook](https://github.com/DeeperPoint/Cosolvent/blob/main/docs/operations-runbook.md).
- **Missing.**
  - A guide for configuration, and one for population.
  - A stable way for wiki knowledge to reach the generated population. Both ends of the
    [generation contract](framework/integration-contracts/commoncontext-to-clientsynth.md) are
    built; for now temporary code and data transfers join them.
  - A stable way to feed a wiki into Cosolvent's reference library, done for now by the same temporary
    means. The code that prepares the library does not read the labels the wiki engine writes.
  - No check that the schema's values and the wiki's vocabulary agree.
  - Proposing a starting schema from a wiki is untried; both twins' schemas were written by hand.

### F · Front end, beside stages 0 to 8

- **What.** The seven screens every market has, saying what this market says, walking the anchor
  story from both sides.
- **Why.** Screens started at deployment are designed in a hurry, after every other decision.
- **How.** [Recipe, track F](framework/manuals/wiki-to-twin-recipe.md#track-f--the-front-end-beside-stages-0-to-8) ·
  [demo mode spec](framework/specs/demo-mode-spec.md) ·
  [front-end developer reference](framework/manuals/frontend-dev-reference.md) ·
  an example to read, [`demo-ui`](demo-ui).
- **Missing.** Automated checks of [the rules](#rules-every-twin-keeps); tested steps for turning a
  twin's screens into an installation's.

### R · Risk handling, beside stages 0 to 8

- **What.** For each outside risk that can stop a deal two parties have already agreed (an exchange
  rate, a freight rate, a tariff, a rule), a protection page in the wiki saying how the trade
  carries it. Then the sponsor's decision on how far the marketplace goes: record the terms the
  parties agree, or also work them out, watch them and connect licensed providers.
- **Why.** Most of what a market needs in order to handle risk is knowledge of its own customs, and
  that belongs in its wiki. Anything that reads a live figure or acts on one is particular to the
  market and is built for it. DeeperPoint's tools forecast nothing, hold no money and set no rate.
- **How.** [Recipe, track R](framework/manuals/wiki-to-twin-recipe.md#track-r--risk-handling-beside-stages-0-to-8) ·
  [protection page form](framework/manuals/protection-page-form.md).
- **Missing.** Protection pages that someone in a trade has read; the first four, for one farm export, rest on
  public documents. For three of the four, those documents did not establish who carries the risk
  by custom, so someone from the trade has to say. The marketplace engine does not yet raise questions from such pages. No market
  has built services of its own.

### 9 · Assemble and deploy

- **What.** The running twin: a static demo that needs no server, a live one, or both. A live one
  needs about 5 to 6 GB with a hosted language model, and no GPU.
- **Why.** It is what the sponsor walks through.
- **How.** [Recipe, stage 9](framework/manuals/wiki-to-twin-recipe.md#stage-9--assemble-and-deploy) ·
  [deployment requirements](framework/reference/deployment-requirements.md) ·
  [story progression system](framework/specs/story-progression-system.md).
- **Missing.** The stage itself. Two administration manuals for it are being corrected before they
  are published. Whether the static demo is always the first release is open.

### E · Experiment and refine

- **What.** The sponsor and developer change the wiki, the invented participants, the rules or the
  screens, compare the results, and change them again.
- **Why.** Mistakes in a market's design are cheap while no real participant depends on it. The
  sponsor judges what is good enough and whether to go ahead; the twin and this recipe help them
  find out.
- **How.** [Recipe, stage E](framework/manuals/wiki-to-twin-recipe.md#stage-e--experiment-and-refine)
  (an outline).
- **Missing.** Worked experiments, a way to compare two versions side by side, and an estimate of the
  time: the hours given for building a twin do not include this stage.

### Installation

- **What.** The marketplace that real participants use: real people in place of invented ones, a
  front end built for daily use, and a sponsor that answers for it.
- **Why.** In a twin a sponsor watches the market behave. In an installation people act on what it
  says, so its standards are stricter.
- **How.** [Recipe, installation](framework/manuals/wiki-to-twin-recipe.md#installation--a-marketplace-for-real-participants)
  (an outline) · [knowledge organization manual](framework/manuals/knowledge-organization-manual.md),
  section 7.
- **Without a twin.** Possible and not recommended: the matching, the screens and the rules meet
  real people without having been tried on invented ones.
- **Missing.** Tested steps, an estimate of time and cost, and an installation to learn from.

### Ask, optional

- **What.** A question page that answers only from the wiki, with citations.
- **Why.** What it cannot answer is the next research. A twin can be built without it.
- **How.** [Recipe, Ask](framework/manuals/wiki-to-twin-recipe.md#ask--optional-beside-the-path).
- **Missing.** It is tied to the first wiki it was built over and is not yet public.

---

## What is expensive to change

- **Where each kind of knowledge lives.** A general wiki for the field, a market wiki inside the
  twin, and participants' profiles and requests in the marketplace are different places. Deciding at
  stage I saves moving pages later.
- **Vocabulary and schema.** Renaming a field or adding a value is free before the population is
  generated and costly after, because a marked population cannot be edited in place.
- **One vocabulary, three engines.** When they disagree, no error appears. See the
  [common metadata guide](framework/manuals/common-metadata-guide.md).
- **Twin or installation.** A twin may hold unconfirmed items, visibly marked. An installation sets
  stricter rules.

---

## Rules every twin keeps

However a twin is put together, these must hold. Not all of them are enforced yet.

| Rule | What enforces it today |
|---|---|
| A person can see that synthetic material is synthetic, on every screen and download | Machine-readable marks, checked when a population is loaded. **ClientSynth marks only its population export, in demo mode.** Its other exports, live streaming, PDFs and images carry no mark on their contents, so the screens and downloads must add it |
| Synthetic and real participants are never mixed | ClientSynth's licence, and Cosolvent's admission by mode. **ClientSynth's production export mode and live streaming write records without the mark, and Cosolvent's production mode refuses only marked records**, so the licence is the safeguard there |
| Nothing identifying is shown before both sides opt in | The engine limits fields by viewer and seals one party to a deal from the other until opt-in, but not on every path ([front-end reference](framework/manuals/frontend-dev-reference.md), section 4) |
| The screens decide no match and no gate; the engine does. A market's own services decide only what is particular to the market, and never override the engine | Convention |
| An invented story is never evidence or precedent | A wiki labelling rule. **Most of the engine's participant paths do not yet filter such material** ([developer notice](notices/2026-11-30-developer-notice.md)) |
| The wiki says a way through exists, never that a person qualifies | A wiki rule |
| A demonstration takes no real sign-up, upload or words sent to a model | Convention |
| A wiki scan reads a site's terms first and skips a site that bars automated tools | A scan rule, checked by a second reader |
| A publisher's contract is named by number. Its text is not stored or shown without the publisher's permission | Convention |

No general automated check of these rules exists yet. Writing the checks is open work.

---

## How a twin or installation is put together

```mermaid
flowchart TB
  R["MarketForge build recipe<br/>what to do, in what order, with which part"]
  R --> W["Wiki engine<br/>the market's knowledge"]
  R --> CS["ClientSynth<br/>invented participants, for twins"]
  R --> CO["Cosolvent<br/>the marketplace engine<br/>and its reference library"]
  R --> MA
  subgraph MA["The market application layer · built for each market"]
    F["Screens<br/>in the market's words"]
    S["The market's own services<br/>where the sponsor wants them"]
  end
  W --> CS
  W --> CO
  CS --> CO
  F --> CO
  S <--> CO
  S --> X["Licensed outside providers<br/>banks, insurers, carriers"]
```

**Three places hold what a market needs.** The tools hold what behaves the same way in every
market. The wiki holds what is true of the market whether or not a deal exists. The market
application layer holds what has to act on one particular deal: the screens, and services such as
working out a risk term two parties have agreed.

**There is no skeleton to copy.** An AI coding agent assembles each twin or installation by following the recipe,
working from the engines, the recorded version of the wiki, the schema and the anchor story. The result is then
checked against the rules above. What must behave identically in every twin, such as marking,
consent and filtering, belongs in the engines rather than in a twin's own code.

Of the assembly stages of the recipe, stage 7 (the pin) is built once and not yet in use; stages 8
and 9 and the checks are not yet written, and the installation is an outline.

| Part | What it does | Where |
|---|---|---|
| **MarketForge build recipe** | Says what to do, in what order and with which part, for a twin or an installation | [Recipe](framework/manuals/wiki-to-twin-recipe.md), CC BY 4.0 |
| **Wiki engine** | Builds and keeps a wiki | [Plugin](plugins/deeperpoint-wiki), MIT |
| **ClientSynth** | Generates synthetic, marked populations | [Repository](https://github.com/DeeperPoint/ClientSynth), Apache 2.0 with added terms: synthetic and real participants are never mixed |
| **Cosolvent** | The marketplace engine: matching, confidential intermediation, the match story and the Deal Brief. It includes a reference library about the trade, prepared from the market's wiki and other curated documents | [Repository](https://github.com/DeeperPoint/Cosolvent), MIT. The code that prepares the library, and can propose a schema, is for now in [a repository of its own, CommonContext](https://github.com/DeeperPoint/CommonContext), MIT |
| **The market application layer** | The screens participants use, in the market's words, and any services particular to the market. Its developer builds it, following the recipe, often by connecting licensed outside providers | The market's own; [`demo-ui`](demo-ui) is an example of the screens |

Before any of this, three tools help decide whether a market is worth building for: the
[intervention matrix](https://deeperpoint.com/intervention-matrix.html), the
[opportunity catalog](https://deeperpoint.com/catalog/index.html) and the
[MarketMap examples](https://deeperpoint.com/marketmaps.html).

---

## Where it stands

The initiative as a whole has three phases, which overlap:

- **The parts:** nearly ready to use together.
- **The recipe:** a prototype, with one twin running and a second close to ready.
- **The fitting:** adjusting a marketplace to its market is just beginning, and no experiment has been run.

In detail:

- **Working today:**
  - **Wiki engine:** the wiki method, done in three wikis. The charter and scan tools have been used
    on two.
  - **ClientSynth:** generates synthetic, marked populations, ahead of time rather than live.
  - **Cosolvent:** the marketplace engine, a first usable beta. The code that turns curated documents
    into its reference library works, and can propose a schema.
  - **MarketForge build recipe:** for a twin, covers the idea, the wiki, the front end and Ask;
    stage 7 is built once, stages 8 and 9 are not written. For an installation, an outline that nobody has followed.
  - **Joining them:** temporary code and data transfers carry wiki knowledge to Cosolvent's reference
    library and to the generated population. Stable mechanisms are to replace these.
- **Twins:** two built, a manufacturing capacity exchange and a job-matching market, with schemas
  written by hand and checked against a wiki. A third is at the idea stage.
- **A demo you can try:** [job matching](https://jobmatch.cosolvent.com), with invented jobseekers
  and employers. It asks for an emailed code before it lets you in.
- **Installations:** none yet. No sponsored marketplace has real participants.

**For developers of the tools.** Gaps found by comparing this method with the engines are written up
as developer notices:

- [2026-11-30: what the engines need before wiki knowledge reaches a participant](notices/2026-11-30-developer-notice.md)

**Where help is wanted:** the recipe's
[list](framework/manuals/wiki-to-twin-recipe.md#where-help-is-wanted), stage by stage. Knowledge of a
market, a market to test on, or a candid reading of a guide that failed you are as useful as code.
See [deeperpoint.com/contribute.html](https://deeperpoint.com/contribute.html).

---

## How this page is kept

- **Documents are revised in a working copy first** and published here at milestones. A pull request
  made here is carried into that copy before the next release.
- **The method is compared with the engines** from time to time, asking two things: what has
  changed, and whether the code does what these documents say.
- **Repository layout and checks** are in [`CONTRIBUTING.md`](CONTRIBUTING.md).
- **The passing grade** for every guide: someone builds a working market from it without asking a
  question it did not anticipate. A place where one failed you is the most useful thing you can
  report. Open an issue first for anything larger than a correction.
- **If you know a market like this,** name it. DeeperPoint drafts a map and a story of it at no charge, as
  time allows; checking them takes you about an hour. [How to start](https://deeperpoint.com/working-together.html).

The documents are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the code
in this repository is MIT. See [`LICENSE`](LICENSE). The engines have their own licences, given above. DeeperPoint is a self-funded initiative with
no investors and no board: [deeperpoint.com](https://deeperpoint.com).
