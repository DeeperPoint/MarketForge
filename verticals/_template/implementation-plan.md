<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# [Vertical Name] — Implementation Plan

> **Vertical:** [Brief description]  
> **Geography:** [Geographic scope]  
> **Date:** YYYY-MM-DD

---

## Track 1: CommonContext — Domain Reference Library

### Objective

Build the reference library and extract the `<vertical>_schema.yaml` for this vertical.

### Starting Category

[Which category of reference documents to begin with, and why — e.g., product specs, regulations, contracts.]

### Reference Documents to Ingest

[Table of 35–40 documents, organized by category. Include source URL and cost (Free / Paid).]

### Domain Schema Structure

[Top-level sections of the schema, with a brief description of each.]

### Deliverables

| # | Deliverable | Status | Effort |
|---|---|---|---|
| 1 | Curated reference library | Not started | |
| 2 | `<vertical>_schema.yaml` | Not started | |
| 3 | Schema refinement memo | Not started | |

### Timeline Estimate

[Phase-by-phase timeline.]

---

## Track 2: Integration Layer

### Objective

Connect CommonContext, ClientSynth, and Cosolvent through defined data contracts and build the demo mode infrastructure.

### Integration Contracts

[Reference framework/integration-contracts/ for the canonical interface specs. Document any vertical-specific adaptations here.]

### Three Operational Modes

[Reference framework/demo-mode-spec.md for the canonical Mode 1/2/3 spec. Document any vertical-specific pre-computation requirements here.]

### Handoff Specification for Dev Team

[P0/P1/P2 prioritized task list for the dev team.]

---

## Track 3: Find an Engineer / Potential Founder

### Ideal Profile

[Domain-specific attributes — background, geography, motivation.]

### Where to Look

[Channels — universities, industry associations, LinkedIn, incubators.]

### What They Would Work On

[CommonContext curation, schema validation, profile review, demo walkthroughs, institutional connections.]

---

## Track 4: Bespoke Demo UI

### Screen-by-Screen Specification

[7-screen spec tailored to this vertical. Reference framework/demo-mode-spec.md for the standard Mode 1/2/3 behavior.]

### UI Technology Stack

[Standard stack: Vite + React or Next.js static export, CSS Modules, static JSON cache, Vercel/Netlify hosting.]

---

## Integration Timeline

```mermaid
gantt
    title [Vertical Name] — Four Tracks
    dateFormat YYYY-MM-DD
    section Track 1: CommonContext
    [Task]  :t1a, YYYY-MM-DD, Nd
    section Track 2: Integration
    [Task]  :t2a, YYYY-MM-DD, Nd
    section Track 3: Engineer Search
    [Task]  :t3a, YYYY-MM-DD, Nd
    section Track 4: Demo UI
    [Task]  :t4a, YYYY-MM-DD, Nd
```

---

## Decision Points Requiring Input

| # | Decision | Options | Recommendation |
|---|---|---|---|
| 1 | [Decision] | [Options] | [Recommendation] |
