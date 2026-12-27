<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge

**From what a market knows to a working twin or installation: what to do, in what order, and why.**

A **thin market** is one where willing buyers and willing sellers exist, a deal would benefit both,
and the deal does not happen. A **digital twin** of such a market is a marketplace built for it and
filled with synthetic, marked participants, so that a sponsor can watch the market behave before any
real person joins. An **installation** is the marketplace that real participants use, run by a
sponsor.

**MarketForge is the build recipe for any new twin or installation.** A developer with an AI coding
agent follows it, using DeeperPoint's tools where they fit and building the market's own front end on
them. This page is the starting point for anyone considering a build.

> **What this is.** DeeperPoint is an open research and development initiative. Its founder is retired
> and pays for it himself. Nothing here is for sale: the recipe and the tools are free to take, under
> the open licences listed [below](#how-a-twin-or-installation-is-put-together). Building a
> marketplace with them takes a sponsor's own time and money: see the
> [estimating guide](framework/reference/twin-build-estimate.md).
>
> **How far it has got.** The design has been tested on paper and in demonstration marketplaces with
> invented participants, and one can be tried today. No marketplace with real participants has run,
> and no organization has agreed to sponsor one.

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
  W["1 · The wiki<br/>a market's knowledge,<br/>sourced and reviewed"] --> T["2 · The twin<br/>the engine, configured,<br/>with synthetic participants"]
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
| [7 · Fix the version](#7--fix-the-version) | One recorded version of the wiki for the twin; updating it is a deliberate step | Developer | Not written |
| [8 · Hand to the twin](#8--hand-to-the-twin) | Configuration, vocabulary, gates, population | Sponsor, developer | Not written |
| [F · Front end](#f--front-end-beside-stages-0-to-8), beside 0 to 8 | The screens, in the market's words | Developer, sponsor | Done by hand, in two twins |
| [9 · Assemble and deploy](#9--assemble-and-deploy) | The running twin | Operator, developer | Not written |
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
  with a lawful alternative does not silently refuse people.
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
- **How.** [Recipe, stage 7](framework/manuals/wiki-to-twin-recipe.md#stage-7--pin-the-export) (the
  intent only) · knowledge organization manual, places 1 to 3.
- **Missing.** The stage itself, and a tested method for the twin's own market wiki.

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
  - A stable way to feed a wiki kept outside CommonContext's own folder into the reference library,
    done for now by the same temporary means. CommonContext does not read the labels the wiki engine
    writes.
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

### 9 · Assemble and deploy

- **What.** The running twin: a static demo that needs no server, a live one, or both. A live one
  needs about 5 to 6 GB with a hosted language model, and no GPU.
- **Why.** It is what the sponsor walks through.
- **How.** [Recipe, stage 9](framework/manuals/wiki-to-twin-recipe.md#stage-9--assemble-and-deploy) ·
  [deployment requirements](framework/reference/deployment-requirements.md) ·
  [story progression system](framework/specs/story-progression-system.md).
- **Missing.** The stage itself. Two administration manuals for it are being corrected before they
  are published. Whether the static demo is always the first release is open.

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
| The screens decide no match and no gate; the server does | Convention |
| An invented story is never evidence or precedent | A wiki labelling rule. **Most of the engine's participant paths do not yet filter such material** ([developer notice](notices/2026-11-30-developer-notice.md)) |
| The wiki says a way through exists, never that a person qualifies | A wiki rule |
| A demonstration takes no real sign-up, upload or words sent to a model | Convention |

No general automated check of these rules exists yet. Writing the checks is open work.

---

## How a twin or installation is put together

```mermaid
flowchart TB
  R["MarketForge build recipe<br/>what to do, in what order, with which part"]
  R --> W["Wiki engine<br/>the market's knowledge"]
  R --> CC["CommonContext<br/>reference library"]
  R --> CS["ClientSynth<br/>invented participants, for twins"]
  R --> CO["Cosolvent<br/>the marketplace engine"]
  R --> F["The market's front end<br/>built for each market"]
  W --> CC
  CC --> CS
  CC --> CO
  CS --> CO
  F --> CO
```

**There is no skeleton to copy.** An AI coding agent assembles each twin or installation by following the recipe,
working from the engines, the recorded version of the wiki, the schema and the anchor story. The result is then
checked against the rules above. What must behave identically in every twin, such as marking,
consent and filtering, belongs in the engines rather than in a twin's own code.

The assembly stages of the recipe (7 to 9) and the checks are not yet written, and the installation
is an outline.

| Part | What it does | Where |
|---|---|---|
| **MarketForge build recipe** | Says what to do, in what order and with which part, for a twin or an installation | [Recipe](framework/manuals/wiki-to-twin-recipe.md), CC BY 4.0 |
| **Wiki engine** | Builds and keeps a wiki | [Plugin](plugins/deeperpoint-wiki), MIT |
| **CommonContext** | Turns curated documents and wiki pages into a marketplace's reference library; can propose a schema | [Repository](https://github.com/DeeperPoint/CommonContext), MIT |
| **ClientSynth** | Generates synthetic, marked populations | [Repository](https://github.com/DeeperPoint/ClientSynth), Apache 2.0 with added terms: synthetic and real participants are never mixed |
| **Cosolvent** | The marketplace engine: matching, confidential intermediation, the match story and the Deal Brief | [Repository](https://github.com/DeeperPoint/Cosolvent), MIT |
| **The market's front end** | The screens participants use, in the market's words. Its developer builds it, following the recipe | The market's own; [`demo-ui`](demo-ui) is an example to read |

Before any of this, three tools help decide whether a market is worth building for: the
[intervention matrix](https://deeperpoint.com/intervention-matrix.html), the
[opportunity catalog](https://deeperpoint.com/catalog/index.html) and the
[MarketMap examples](https://deeperpoint.com/marketmaps.html).

---

## Where it stands

- **Working today:**
  - **Wiki engine:** the wiki method, done in two wikis. The charter and scan tools have been used
    on one.
  - **CommonContext:** turns curated documents into a marketplace's reference library and can
    propose a schema.
  - **ClientSynth:** generates synthetic, marked populations, ahead of time rather than live.
  - **Cosolvent:** the marketplace engine, a first usable beta.
  - **MarketForge build recipe:** for a twin, covers the idea, the wiki, the front end and Ask;
    stages 7 to 9 are not written. For an installation, an outline that nobody has followed.
  - **Joining them:** temporary code and data transfers carry wiki knowledge to CommonContext and
    to the generated population. Stable mechanisms are to replace these.
- **Twins:** two built, a manufacturing capacity exchange and a job-matching market, with schemas
  written by hand and checked against a wiki.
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

The documents are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the code
in this repository is MIT. See [`LICENSE`](LICENSE). The engines have their own licences, given above. DeeperPoint is a self-funded initiative with
no investors and no board: [deeperpoint.com](https://deeperpoint.com).
