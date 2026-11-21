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
| [Managing Common Metadata Across the Three Engines](manuals/common-metadata-guide.md) | draft | Mustafa Uzumeri | How one vocabulary stays consistent across CommonContext, ClientSynth and Cosolvent — what derives from what, where drift happens, how to detect it, and which decisions cannot be walked back. v0. |
| [Sponsor Guide — Building the Wiki That Powers Your Market](manuals/sponsor-wiki-guide.md) | draft | Mustafa Uzumeri | A guide for a market sponsor building the domain wiki their marketplace runs on — what to gather, how to curate it, the tooling, and how to know when it is done. v0, generalised from one twin; revised after each of the three. |
| [Wiki to Twin — the Build Recipe](manuals/wiki-to-twin-recipe.md) | draft | Mustafa Uzumeri | The build procedure for a new digital twin, starting with its domain wiki. Stages 0 to 6 (charter to the closed lint) and the optional Ask section are written from one worked wiki; stages 7 to 9 (pin, hand-over, deployment) are marked stubs until the twin wiring is finished. |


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


## Integration Contracts

Interface specs between CommonContext, ClientSynth, and Cosolvent.

| Document | Status | Owner | Summary |
|---|---|---|---|
| [ClientSynth -> Cosolvent — Integration Contract](integration-contracts/clientsynth-to-cosolvent.md) | canonical | Mustafa Uzumeri | Data contract for exporting ClientSynth synthetic profiles into Cosolvent. |
| [CommonContext -> ClientSynth — Integration Contract](integration-contracts/commoncontext-to-clientsynth.md) | canonical | Mustafa Uzumeri | Contract for CommonContext supplying domain schema and vocabulary to ClientSynth. |
| [CommonContext -> Cosolvent — Integration Contract](integration-contracts/commoncontext-to-cosolvent.md) | canonical | Mustafa Uzumeri | Data contract for loading CommonContext knowledge chunks into the Cosolvent reference library. |
| [Integration Contracts — Implementation Status](integration-contracts/IMPLEMENTATION-STATUS.md) | canonical | Mustafa Uzumeri | What each integration contract actually has built, verified by direct survey of the engine repos. |


## Guides housed outside `framework/`

Part of the guide series, deliberately not in this folder. **Each is listed here so the
series is findable from one place, and linked rather than copied** — a guide restated in
two locations will disagree, and the reader who hits the wrong one first gets the stale
answer.

| Document | For | Why it lives there |
|---|---|---|
| [`BUILDING-A-TWIN.md`](../BUILDING-A-TWIN.md) | sponsor + developer | The reading path across the whole guide set. It indexes this folder, so it cannot live inside it |


## Relationship to Verticals

Each vertical's `implementation-plan.md` references these framework documents
rather than duplicating them. When a framework spec changes, every vertical
inherits the update.
