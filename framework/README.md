<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->
<!-- GENERATED FILE — do not edit by hand. Run: python automation/src/docs/indexer.py -->

# MarketForge Framework — Shared Design Content

Design artifacts shared across all verticals — specs, manuals, process docs, and
integration contracts that apply regardless of which thin market is being built.
Docs are grouped by purpose; each carries frontmatter (`status`, `owner`,
`updated`) and this index is regenerated from it.

**Add a doc:** `python automation/src/docs/newdoc.py "Title" --category <category>` —
it scaffolds the file in the right folder with valid frontmatter, then this index
picks it up.


## Specifications

Canonical specs — the authoritative 'how it works' for the platform.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [Deal Framework Taxonomy — How Deals Actually Start](specs/deal-framework-taxonomy.md) | draft | Mustafa Uzumeri | Five-scenario taxonomy of how deals start (standard contracts, dominant-party, no-framework, regulatory, precedent). |
| [Evidence Relevance Tiers](specs/evidence-relevance-tiers.md) | draft | Mustafa Uzumeri | Three-tier grading of the signals that inform the reveal/deal decision, with a labeling discipline. |
| [MarketForge Demo Mode — Canonical Specification](specs/demo-mode-spec.md) | canonical | Mustafa Uzumeri | Canonical spec for Modes 1, 2, and 3 (Showcase / Live / Full orchestrated). |
| [The Story Progression System](specs/story-progression-system.md) | canonical | Mustafa Uzumeri | Deal-assembly design — building the Deal Brief through witnessed milestones (the Mode-2 deal machinery). |
| [Thin-Market Demo Playbook](specs/thin-market-demo-playbook.md) | canonical | Mustafa Uzumeri | Playbook for building a demo site for an arbitrary thin-market topic. |


## Manuals & Guides

Operator and adopter how-tos — step-by-step for building and running.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [Framework Docs — A Simple Guide](manuals/framework-docs-guide.md) | canonical | dev-team | Guide to how the framework/ documents are organized and how to add one. |
| [Front-End Developer Reference — API Calls, Hooks and Invariants](manuals/frontend-dev-reference.md) | draft | Mustafa Uzumeri | What a developer building a market front end needs from the Cosolvent API — the screen-to-call map, the server-side hooks, the invariants a front end can break, and the Mode 1/Mode 2 contract. v0. |
| [Knowledge Organization Manual](manuals/knowledge-organization-manual.md) | draft | Mustafa Uzumeri | Where the knowledge behind a matching marketplace lives (general wikis, layers, market wikis, profiles, requests, vocabulary, the operational record), what each place is for, what may flow between them, and how each is built. A framework, revised as markets are built; each section carries its state. Work in progress. |
| [Managing Common Metadata Across the Three Engines](manuals/common-metadata-guide.md) | draft | Mustafa Uzumeri | How one vocabulary stays consistent across CommonContext, ClientSynth and Cosolvent — what derives from what, where drift happens, how to detect it, and which decisions cannot be walked back. v0, reviewed against the engines on 2026-11-29. |
| [MarketForge Build Recipe — from an idea to a twin or installation](manuals/wiki-to-twin-recipe.md) | draft | Mustafa Uzumeri | The build recipe for any new twin or installation, from the idea through its wikis to the running market. Stage I (idea), stages 0 to 6 (charter to the closed lint) and the optional Ask section are written from two worked wikis; track F (the market's front end, beside stages 0 to 8) is written from two twins' screens; stage 7 (pin) is built once in the job-matching twin, not yet in use; stages 8 and 9 (hand-over, deployment) are marked stubs until the twin wiring is finished. Stage E (experiment and refine) and the installation section are outlines nobody has followed. Work in progress. |
| [Sponsor Guide — Building the Wiki That Powers Your Market](manuals/sponsor-wiki-guide.md) | draft | Mustafa Uzumeri | A guide for a market sponsor building the domain wiki their marketplace runs on — what to gather, how to curate it, the tooling, and how to know when it is done. v0, generalised from one twin; revised after each of the three. Tooling section rewritten against the wiki engine and the engines on 2026-11-29. |
| [The Protection Page Form — for Any Wiki That Supports a Matching Marketplace](manuals/protection-page-form.md) | draft | Mustafa Uzumeri | How a market wiki records one outside risk to a deal and how the trade carries it — the fields, the fixed headings, the split between a general wiki and a market wiki, and how a page meets a deal. Second version, revised after three pages from one market; no practitioner has read one yet. Work in progress. |
| [The Story Form — for Any Wiki That Supports a Matching Marketplace](manuals/story-form.md) | draft | Mustafa Uzumeri | How a wiki that supports a matching marketplace writes its stories, real or constructed — the seven fields that say whether a story happened and how it may be used, the page's label and sections, and how a marketplace may use a story safely. First version, from one wiki; work in progress. |


## Process & Governance

How work moves and is decided — promotion discipline, worklists, ledgers.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [Alternative Route Acquisition](process/alternative-route-acquisition.md) | draft | Mustafa Uzumeri | How to find and structure the approved alternative routes that turn a blocked match into a viable deal — gate-driven acquisition, the ten places routes hide, the admissibility bar, and the record CommonContext holds. |
| [Design Process — Demo to Shared Core](process/design-process.md) | canonical | Mustafa Uzumeri | The membrane discipline: rule of two, mechanism-vs-policy razor, three-rung promotion ladder. |
| [Promotion Ledger — Demo Features → Shared Core](process/promotion-ledger.md) | canonical | Mustafa Uzumeri | Live record of which demo features have graduated toward the shared core. |


## Reference

Summaries, compendia, and background that other docs point to.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [Deployment Requirements — What a Host Needs](reference/deployment-requirements.md) | draft | Mustafa Uzumeri | What Mode 1, Mode 2 and provisioning actually need from a machine — memory, storage, GPU, and the one arm64 image to check. |
| [Market Variables — What a Market Instantiates, and Where Each Lives](reference/market-variables.md) | draft | Mustafa Uzumeri | The map from every variable a market instantiates to where it is defined, what derives from it, who decides it, and which guide covers the decision. An index, never a copy. |
| [Twin Build Estimate — Scope, Skills, Hours and Schedule](reference/twin-build-estimate.md) | draft | Mustafa Uzumeri | How to estimate what it takes to stand up a digital twin: the questions to answer, the roles and skills, a task catalogue keyed to the build recipe's stages with hours by role, the order the tasks must run in, how to turn hours into a schedule and a Gantt chart, and how actual hours are recorded so the estimates improve. Hours are estimates; few are measured. |


## Integration Contracts

Interface specs between CommonContext, ClientSynth, and Cosolvent.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [ClientSynth -> Cosolvent — Integration Contract](integration-contracts/clientsynth-to-cosolvent.md) | canonical | Mustafa Uzumeri | Data contract for exporting ClientSynth synthetic profiles into Cosolvent. |
| [CommonContext -> ClientSynth — Integration Contract](integration-contracts/commoncontext-to-clientsynth.md) | canonical | Mustafa Uzumeri | Contract for CommonContext compiling wiki pages (vocabulary, rules, example values, persona axes) into the generation contract ClientSynth reads. Both halves built; not yet connected in a run. |
| [CommonContext -> Cosolvent — Integration Contract](integration-contracts/commoncontext-to-cosolvent.md) | canonical | Mustafa Uzumeri | Data contract for loading CommonContext knowledge chunks into the Cosolvent reference library. |
| [Integration Contracts — Implementation Status](integration-contracts/IMPLEMENTATION-STATUS.md) | canonical | Mustafa Uzumeri | What each integration contract actually has built, verified by direct survey of the engine repos. |


## Guides housed outside `framework/`

Part of the guide series, deliberately not in this folder. **Each is listed here so the
series is findable from one place, and linked rather than copied** — a guide restated in
two locations will disagree, and the reader who hits the wrong one first gets the stale
answer.

| Document | For | Why it lives there |
|---|---|---|
| [`BUILDING-A-TWIN.md`](../BUILDING-A-TWIN.md) | sponsor + developer | The index of the suite: every document, stage by stage, with its state. It indexes this folder, so it cannot live inside it |
| [`plugins/deeperpoint-wiki/`](../plugins/deeperpoint-wiki/README.md) | developer | The wiki engine, with the charter and scan skills and their forms (the charter template, the question bank, the scan and check briefs). It is installed as a plugin from there |


## Relationship to Verticals

Each vertical's `implementation-plan.md` references these framework documents
rather than duplicating them. When a framework spec changes, every vertical
inherits the update.
