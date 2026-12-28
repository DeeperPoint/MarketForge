---
title: Market Variables — What a Market Instantiates, and Where Each Lives
status: draft
category: reference
owner: Mustafa Uzumeri
updated: '2026-12-19'
summary: The map from every variable a market instantiates to where it is defined, what derives from it, who decides it, and which guide covers the decision. An index, never a copy.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Market Variables — what a market instantiates, and where each lives

> **Ruling, 2026-09-06.** *The housing and maintenance for the guides **and their underlying
> variables** is the mission for MarketForge.*

The [guides](../manuals/) say **how to decide**. This says **what there is to decide, where each
answer lives, and what breaks downstream when it changes.** A guide without its variables is advice;
variables without a guide are a form nobody can fill in.

> ### ⛔ This is a map, not a copy
>
> Every row **points at** the file where a variable is defined. It never restates a definition.
>
> That is not tidiness — it is this repository obeying its own rule. *Fix drift at the source and
> re-derive; never patch the output* ([`../manuals/common-metadata-guide.md`](../manuals/common-metadata-guide.md)).
> A registry that copied definitions would become the second source of truth the metadata guide
> exists to prevent, and would be wrong within a month.

---

## The variable groups, in dependency order

Each group derives from the ones above it. **That order is why they are listed this way** — items
that look parallel are serial.

| # | Group | Defined in | Derives to | Decided by | Guide |
|---|---|---|---|---|---|
| **1** | **Market scope** — the 12 intake answers | [`topic_descriptor.yaml`](topic_descriptor.yaml) → each market's copy, in its own repository | Everything below | sponsor + owner | [playbook §3](../specs/thin-market-demo-playbook.md) |
| **2** | **Domain knowledge** — pages, provenance, routes | the domain wiki (per market) | vocabulary, reference library | **sponsor / domain champion** | [sponsor-wiki-guide](../manuals/sponsor-wiki-guide.md) |
| **3** | **Alternative routes** — gate → route relations | 🔴 **no home yet** | conditional matching, facilitator roster | champion proposes, owner rules | [alternative-route-acquisition](../process/alternative-route-acquisition.md) |
| **4** | **Controlled vocabulary** — the terms matching hinges on | wiki → `vocab.generated.yaml` (+ overrides overlay) | schema field options | derived; overrides are deliberate | [common-metadata-guide](../manuals/common-metadata-guide.md) |
| **5** | **Domain schema** — roles, fields, types, `allowed_values` | `CommonContext/schemas/<vertical>_schema.yaml` | `marketplace.yaml`, population constraints, reference tags | owner + champion | [common-metadata-guide](../manuals/common-metadata-guide.md) |
| **6** | **Matching policy** — weights, slots, hard gates, tiers | `marketplace.yaml` (per twin) | what matches, and what is refused | **owner** | 🔴 **guide not written** |
| **7** | **Population** — counts, distributions, controlled incompleteness | `population/` generation spec | the synthetic roster, watermarked | operator | 🔴 **guide not written** |
| **8** | **Provenance tags** — `W` wiki / `D` demo-invented / `I` interpretive | schema element annotations | honesty of every claim above | whoever authors the element | [sponsor-wiki-guide §8](../manuals/sponsor-wiki-guide.md) |
| **9** | **Runtime hooks** — `DEMO_MODE`, provider keys, feature flags | engine config / `.env` | what the API will answer at all | operator | [frontend-dev-reference §3](../manuals/frontend-dev-reference.md) |
| **10** | **Presentation** — copy, theme, sponsor voice | the twin's `frontend/` | what a visitor reads | sponsor voice, dev implements | [frontend-dev-reference](../manuals/frontend-dev-reference.md) |
| **11** | **Outside risks** — which bind, how the trade carries each, how far the marketplace goes | protection pages in the wiki; the level chosen, among the sponsor's rulings | the questions raised in deal assembly, the terms a deal records, the market's own services if any | **sponsor** | [recipe, track R](../manuals/wiki-to-twin-recipe.md#track-r--risk-handling-beside-stages-0-to-8); [protection page form](../manuals/protection-page-form.md) |

**Groups 1–5 are the market. Groups 6–10 are how it behaves and how it looks.** Group 11, added
2026-12-19, is knowledge like group 2 and is listed last because nothing above depends on it. The split matters:
1–5 are policy a sponsor owns; 9–10 are operational; and **6 is the densest judgment in the build**
with no guide covering it.

---

## Which changes are one-way doors

**Provisioning runs once.** That single fact splits every variable above into cheap and expensive,
and the boundary is population generation.

| Group | Before population | After |
|---|---|---|
| 1 scope · 2 knowledge · 3 routes | free — that is what the phase is for | routes stay cheap; scope does not |
| **4 vocabulary · 5 schema** | **free — re-derive** | ⛔ **invalidates the population *and* any precomputed cache**, and a watermarked population cannot be edited in place |
| 6 matching policy | free | re-runs matching; cache regenerates. Moderate |
| 8 provenance tags | free | free — they annotate, they do not generate |
| 9 hooks · 10 presentation | free | free |
| 11 outside risks | free | free — a page informs and generates nothing; a market can move to a higher level later |

**So the expensive band is narrow and specific: groups 4 and 5.** That is where to spend
disproportionate care before Phase 4, and it is the practical reason the metadata guide exists.

---

## Maintenance — what "housing" actually obliges

Housing a variable is not filing it. It carries four standing duties, and each already has a
mechanism or a named gap:

| Duty | Mechanism | State |
|---|---|---|
| **A defined home** — exactly one file owns each variable | this map | 🟡 groups 3, 6, 7 are under-housed |
| **Derivation is re-runnable** — output regenerates identically from source | content-hashed, byte-stable exporters; `--check` flags staleness | 🟢 built, 🔴 not gated in CI |
| **Drift is detectable** — names and values still agree across consumers | a vocabulary reconciler (each twin carries its own; none is published yet); read the **`via`** column, not the headline | 🟢 built, 🟡 aliases hide drift |
| **Currency** — the answer is still true | edition triggers for routes; review cadence for the rest | 🔴 unbuilt |

---

## The unhoused, as of 2026-09-06

**This section is the maintenance agenda**, and it is the honest state rather than the intended one.

| Gap | Consequence |
|---|---|
| ~~`topic_descriptor.yaml` absent from `_template`~~ | ✅ **Closed 2026-09-06.** The playbook had claimed since writing that it was *"added to the `_template`"*; it never existed. **The most upstream variable set in the system had no file** — a clean illustration of why this ruling was needed. The template folder was retired on 2026-12-01 and the form moved beside this page |
| **Routes have no content class** (group 3) | A route is a *relation*, not a document, so no combination of existing tags expresses it |
| **`standard_body` / `standards_body` / `standards_bodies`** | One concept, three spellings, resolved by alias since 2026-07-02. Sits directly in front of the standards-heavy route work |
| **CommonContext → ClientSynth adapter missing** | Group 4 does not reach group 7: the import succeeds and generates generic placeholders, silently |
| **No guide for group 6** (matching policy) | The densest vertical-specific judgment in the build, and the place route policy lands, is undocumented |
| **No guide for group 7** (population) | Watermarking, distributions and controlled incompleteness are operator knowledge not yet written down |
| **No `--check` gate in CI** | The tooling supports staleness detection; nothing enforces it |

---

## See also

- [`../manuals/`](../manuals/) — the guide series; each covers the decisions for one or more groups above
- [`../manuals/common-metadata-guide.md`](../manuals/common-metadata-guide.md) — how groups 4 and 5 stay consistent across three engines
- [`../specs/thin-market-demo-playbook.md`](../specs/thin-market-demo-playbook.md) §3 — the descriptor's twelve questions
- [`../integration-contracts/`](../integration-contracts/) — the formal seams between engines
