---
title: Thin-Market Demo Playbook
status: canonical
category: specs
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: Playbook for building a demo site for an arbitrary thin-market topic.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Thin-Market Demo Playbook — Building a Demo Site for an Arbitrary Market Topic

> **Date:** 2026-07-01
> **Status:** Adopted 2026-07-01 (rulings below). Parts are overtaken by later engine work, and the order of a build is now set by the [wiki-to-twin recipe](../manuals/wiki-to-twin-recipe.md). Section 3, the intake questions, is still the intake form the recipe uses.
> **Question addressed:** How do we generalize what was built for the capacity-exchange demo into a repeatable playbook, so that a thin market can be *illustrated* — as a working demo site — for any market topic?
>
> **Ruling, 2026-07-01:**
> 1. **Repeatable playbook**, not a single meta-demo site. Each topic gets its own demo built from a shared template + pipeline.
> 2. **Mode 1 (static showcase) first**, designed so migration to Mode 2/3 requires **no backtracking**.
> 3. **Tiered knowledge layer:** an LLM-synthesized, provenance-tagged "wiki-lite" is acceptable for a demo; the full curated wiki (the pattern of the manufacturing wiki) is the upgrade path for verticals that go live.
> 4. **Topic sequence as a generalization test:** the second topic is the one that falsifies the most assumptions while staying bilateral (in the manufacturing series, **used machinery**, *The Machine Under the Tarp*); the third introduces compound n-party assembly (**certification bridge**, *The Certification Bridge*).
> 5. **End goal:** beyond topic #3, the playbook matures into a **generation methodology** — the ability to produce new demos, and eventually Mode-2 systems, for applications *much different* from manufacturing (see §9).

**Sources reviewed:** the 9-part *Shadow Capacity* blog series (deeperpoint.com); the [demo-mode specification](demo-mode-spec.md); and several documents that are not published with this repository: the project README as it then stood, an analysis of how CommonContext integrates with Cosolvent, a marketplace-creation guide, the alignment review of the capacity-exchange demo against the blog series, and the READMEs of the capacity-exchange twin and of the manufacturing wiki. Where this playbook cites one of those ("the integration analysis", "the creation guide", "the alignment review", "the capacity schema"), the citation is kept as provenance; the document itself is not available here. The integration contracts as they now stand are in [`../integration-contracts/`](../integration-contracts/README.md).

---

## 1. What the sources teach, in one page

### 1.1 The blog series is the requirements document

The *Shadow Capacity* series is not marketing sitting beside the product — it is the **specification of what every demo must dramatize**. The anchor post names the single structural condition ("capability present but invisible, inaccessible, or strategically concealed") and its four suppression mechanisms:

1. **Strategic concealment** — admitting surplus signals weakness; admitting shortage signals unreliability. Both sides hide.
2. **Institutional fragmentation** — the pieces of a compound solution exist but no one assembles them.
3. **Vocabulary mismatch** — both sides hold the knowledge but speak different languages about the same problem.
4. **Pricing architecture** — services priced for large firms lock out small ones; fractional assembly would cut cost 40–60% but nobody can see all the pieces.

Every demo screen should be traceable to one of these four. If a screen doesn't dramatize a suppression mechanism being defeated, it's decoration.

The series also demonstrates the **breadth of "arbitrary topic"** within a single sector — each scenario post stresses a *different axis* of thin-market physics:

| Series post | Market topic | Axis it stresses |
|---|---|---|
| *The Idle Shift* (pt 5) | Machine-time spot rental | Temporal perishability + strategic concealment |
| *The Tensile Test* (pt 4) | Institutional lab time | Institutional invisibility (capacity nobody markets) |
| *The Machine Between Shifts* (pt 6) | Additive/DMLS capacity | Regulatory vocabulary (QMS) as the barrier |
| *The Welder Who Wrote Firewalls* (pt 7) | Fractional human expertise | Capability locked inside people, invisible to employers' outsiders |
| *The Machine Under the Tarp* (pt 8) | Used machinery with provenance | Documentation/provenance as the value carrier |
| *The Certification Bridge* (pt 3) | Fractional certification team | **Compound, multi-party assembly** (not bilateral) |
| *The Regulatory Escape Hatch* (pt 9) | Alternative compliance routes | CommonContext as deal-unblocker (knowledge, not matching) |
| *The Portfolio Effect* (pt 2) | (theory) | Pooling arithmetic — why aggregation creates value |

A playbook that can express all eight of these rows can express an arbitrary topic. This table is the **stress-test suite** for the parameterization in §3.

### 1.2 The capacity-exchange demo is the reference implementation

The capacity-exchange twin's repository already declares itself "the canonical reference implementation + playbook." Its pipeline is the invariant spine:

```
knowledge (wiki or wiki-lite) → schema + vocab → ClientSynth population → watermark
  → Cosolvent ingest + match → marketplace.yaml + scoring → Mode-1 precompute → cache → 7-screen FE
```

Its hard-won lessons, which the playbook must institutionalize rather than re-learn per topic:

- **Story-first design.** The alignment review exists because the demo drifted from the blog series (US/ITAR vs. Ontario). The fix wasn't just editing the schema — it was recognizing that **the anchor blog story is the acceptance test** for the demo.
- **Authoring artifacts are not design choices.** The US scoping crept in through an author's context, not a decision. The playbook must make geography, currency, and regulatory regime **explicit topic parameters with Canada-first defaults** (CA jurisdictions, CAD, CGP-soft not ITAR-hard), so defaults can't silently drift.
- **Provenance tags on every schema element** (`W`=wiki, `D`=demo-invented, `I`=interpretive) — this is what makes wiki-lite (§4) honest.
- **Generated + overrides split** for vocab: derived files are never hand-edited; hand adjustments live in an overrides overlay ("staging pen; promote upstream").
- **Dual representation** (canonical field ⊕ raw prose; gate on canonical, judge nuance on raw) is the pattern that makes the blog stories — where participants describe their position *in their own voice* — eventually real. L-1/L-2 (whole-profile and buyer-side free-form extraction) are live-mode requirements, but the *data shape* must exist from day one.
- **Synthetic watermark gates open release.** Non-negotiable, every topic.

### 1.3 The knowledge layer is the bottleneck — and it's tiered by design

The manufacturing wiki demonstrates the full approach: an agentic, compounding, provenance-tracked wiki (`/wiki-ingest`, `/wiki-query`, `/wiki-lint`, frontmatter schemas, validation script). It is also the slowest step — only ~22% of the capacity-exchange vocabulary is currently wiki-backed, and the demo shipped anyway *because the provenance tags made the gap visible instead of hidden*. That is the licence for wiki-lite: a demo does not need a full wiki, it needs **honest provenance**.

### 1.4 The integration analysis defines the contract that prevents backtracking

The CommonContext→Cosolvent analysis (Option B, recommended) establishes the architecture the demos must anticipate: Cosolvent natively owns the **runtime** knowledge module (reference tables, retrieval, domain Q&A, gap signals); CommonContext remains an **external curation utility** whose output conforms to Cosolvent's admin-API payload contract. For demos this means: produce knowledge packs as **files conforming to that ingestion contract** (the "C0 file export" carried-over decision), so a Mode-2 upgrade is `cosolvent load-references`, not a rework.

---

## 2. The invariant core vs. the topic parameters

The generalization claim of this playbook: **everything below the line is built once; everything above the line is a per-topic authoring exercise.**

### Invariant (build once, reuse for every topic)

| Component | Source of the invariant |
|---|---|
| Three-role model: Supply / Demand / Facilitators (with subtypes) | marketplace-creation-guide §2 |
| Three-tier visibility (`public` / `protected` / `private`) + embedding-includes-private invariant | capacity schema; alignment review §Support-1 |
| Anonymous match → structured disclosure → identity reveal on `mutual_opt_in` | *The Idle Shift*; alignment review §Support-2 |
| The **role-flip** ("same deal from the other side") via inverse match cache | alignment review §Support-3 — "the emotional payload" |
| Deal Brief as a **non-contract** structured handoff | alignment review §Support-4 |
| Loop-1 dramatization: "complete your profile → score jumps" (base/full cached states) | capacity-exchange headline mechanic |
| Generative Match Story engine + Loop-3 privacy gate | demo-mode-spec |
| Dual-representation field pattern (canonical ⊕ raw) | capacity schema |
| Synthetic watermark | pipeline spec; release gate |
| Mode-1 precompute → static JSON cache, shaped as the live API would shape it | materialization spec |
| The 7-screen FE skeleton (Landing → Role Picker → Profile → Dashboard → Match Report/Story → Deal Assembly/Reveal → Role Switch) | demo-mode-spec |
| Vocab pipeline: `*_vocab.generated.yaml` (derived) + `*_vocab.overrides.yaml` (hand overlay) | the capacity-exchange twin |
| Provenance tag scheme W / D / I on schema elements | the capacity-exchange twin |

### Per-topic parameters (the "topic descriptor" — see §3)

| Parameter | Capacity-exchange value | Why it varies |
|---|---|---|
| Anchor story | *The Idle Shift* | Acceptance test; every topic needs one |
| Participant schema fields | machine specs, certs, tolerances | The domain's matching physics |
| Tradeable unit | machine-hours in windows | hours / units / one-off asset / fractional retainer / knowledge session |
| Perishability | high (idle shift gone tomorrow) | Drives urgency mechanics and temporal matching weight |
| Hard gates vs. soft dimensions | certs hard; CGP soft | The regulatory regime; **default: gates soft unless the domain proves otherwise** (the ITAR lesson) |
| Facilitator roster + injection triggers | inspector, logistics, export broker (optional) | Which third parties make deals succeed |
| Deal instruments vocabulary | PO, MSA, recurring_program, service_agreement (+ gap: capacity_rental) | The topic's native contracting form — include the story's instrument (G-3 lesson) |
| Match arity | bilateral + facilitator sub-deals | *Certification Bridge* needs compound n-party assembly — see §6 risk |
| Geography / currency / jurisdiction | Ontario corridor, CAD, CA | Explicit config; **Canada-first default** |
| Sponsor persona | a manufacturing industry association | Who plausibly runs this market (association, polytechnic, government) |
| Knowledge pack | manufacturing-wiki subset + wiki-lite fill | §4 tiers |
| Population spec | counts, distributions, incompleteness rates, dual-rep fields | ClientSynth generation brief |
| Value-driver surfacing | rate benchmarks $185–280/hr, disclosure templates | The G-4 lesson: the CommonContext value-add must appear on-screen, not just ground the narrative |

---

## 3. The topic descriptor — the intake form for a new market topic

A new demo starts by answering ~12 questions in a single YAML file ([`topic_descriptor.yaml`](../reference/topic_descriptor.yaml), in `framework/reference/`). Everything downstream is derived from it. Drafting one should take an afternoon, not a workshop:

1. **Anchor story** — which narrative (existing blog post, or one written first) is this demo the staging of? *If no story exists, write it before any schema work — the capacity-exchange sequence (story → prospectus → schema → alignment review) is the proven order.*
2. **Who hides what, and why?** (map to the four suppression mechanisms in §1.1 — at least one must be load-bearing)
3. **Supply role(s)** — who has the shadow capacity, and what fields describe it?
4. **Demand role(s)** — who needs it, and what fields describe the need?
5. **Facilitator roster** — which third parties unlock deals, with injection triggers, and which are optional?
6. **Tradeable unit + perishability** — what exactly changes hands, and does it expire?
7. **Deal instrument(s)** — including the instrument the anchor story actually uses.
8. **Hard gates** — the (short) list of genuinely disqualifying conditions; everything else is a soft scored dimension.
9. **Vocabulary seeds** — the 5–10 controlled vocabularies matching will hinge on (certs, materials, standards, regions…).
10. **Geography / currency / regulatory regime** — explicit; Canada-first unless the topic dictates otherwise.
11. **Sponsor persona** — who would run this market, and what would their branding/voice be on screen 1.
12. **Knowledge tier** (§4) and the 3–5 reference documents that would anchor a wiki-lite pack.

The eight series rows in §1.1 are the validation set: if the descriptor format can express *The Certification Bridge* (compound assembly) and *The Machine Under the Tarp* (provenance-carried asset sale) as comfortably as *The Idle Shift*, it is general enough.

---

## 4. The tiered knowledge layer (decided: wiki-lite first)

| Tier | What it is | Provenance tag mix | Good enough for |
|---|---|---|---|
| **T0 — LLM-only** | Schema/vocab/stories synthesized directly by the LLM, no external documents | All `I`/`D` | Internal sketches only — **not** publishable demos |
| **T1 — Wiki-lite** (default for demos) | 3–5 real reference documents (standards excerpts, rate cards, contract templates) ingested via CommonContext converters into a small provenance-tagged pack: ~10–20 concept/source pages + the vocab seeds, validated with the conventions of the manufacturing wiki's validation script | Key vocab `W`-backed; the long tail `I` with tags visible | Public Mode-1 demos; the tags make honesty auditable |
| **T2 — Full wiki** | The manufacturing wiki's pattern: compounding vault, `/wiki-ingest`, `/wiki-lint`, Dataview dashboards, feed_probe acquisition | Target: majority `W` | Verticals promoted toward a live market (Mode 2/3) |

Rules that make the tiers safe:

- **The tags are the contract.** A T1 pack must carry the same W/D/I frontmatter discipline as the manufacturing wiki, so upgrading to T2 is *filling in `I`→`W`*, not restructuring.
- **Same file formats at every tier.** A wiki-lite pack is a small version of the manufacturing wiki, not a different artifact — the wiki→schema/vocab exporter (build step 1 of the capacity-exchange order, the CommonContext fork) must run unchanged against T1 and T2.
- **Export conforms to the Cosolvent ingestion contract** (the `reference_document:` YAML payload from the integration analysis §6), so the pack loads into a Mode-2 backend without conversion.
- The **escape-hatch pattern** (*The Regulatory Escape Hatch*, creation-guide Steps 5–6) is a T1 requirement wherever question 8 of the descriptor produced hard gates: for each gate, ingest at least one alternative compliance route. This is a signature differentiator and cheap to include per topic.

---

## 5. The playbook — steps to a new demo site

Once the template assets exist (Wave 1, §7), a new topic proceeds:

| Step | Action | Reuses | Per-topic effort |
|---|---|---|---|
| 0 | Write/choose the **anchor story**; fill `topic_descriptor.yaml` | series style; the intake form | 1–2 days |
| 1 | Assemble the **T1 knowledge pack** (ingest 3–5 documents; escape hatches for each hard gate) | CommonContext converters; the manufacturing wiki's conventions | 2–4 days |
| 2 | Run **wiki→schema/vocab exporter**; hand-tune via `overrides.yaml`; tag provenance | exporter (shared); capacity schema as structural example | 2–3 days |
| 3 | **Population**: `clientsynth_import.yaml` + `population_spec.yaml` (counts, distributions, controlled incompleteness, dual-rep fields, facilitator roster) → generate → **watermark** | ClientSynth; watermark spec verbatim | 2–3 days |
| 4 | **Marketplace config + scoring**: `marketplace.yaml`; weights/slots/gates in the matching extension | Cosolvent; matching-extension pattern | 2–3 days |
| 5 | **Mode-1 precompute** → cache (match cache + public profile/gallery projections) | mode1_precompute + materialization specs verbatim | 1–2 days |
| 6 | **FE**: instantiate the 7-screen frontend from the shared fork; swap design tokens, copy, sponsor persona | frontend template | 2–3 days |
| 7 | **Alignment review as release gate** (see below), then publish (Vercel/Netlify static; link from the vertical's blog story) | alignment-review checklist | 1 day |

**Total: roughly 2–3 weeks per topic** once the shared assets exist — dominated by steps 1–3, which is why the wiki-lite decision matters.

### Step 7 — the alignment review, institutionalized

What was done ad hoc for capacity-exchange becomes a standard gate. Checklist (derived from the review's findings):

- [ ] The anchor story's protagonists **would pass the demo's own gates** (the ITAR lesson — a demo must never exclude its own flagship characters).
- [ ] The story's deal instrument exists in the vocab (G-3).
- [ ] Rate benchmarks / templates / escape hatches from the knowledge pack **appear on-screen** in the FE or Deal Brief value-drivers (G-4).
- [ ] Confidentiality → anonymous match → mutual-opt-in reveal → role-flip all reachable in the cached walkthrough.
- [ ] Loop-1 base/full states cached; score-jump demonstrable.
- [ ] Watermark verified on every synthetic record.
- [ ] Geography/currency/regulatory values match the descriptor (no authoring drift).
- [ ] Every `D`/`I`-tagged schema element that is *load-bearing for matching* has been consciously accepted or upgraded to `W`.

---

## 6. No-backtrack rules for Mode 2/3 (decided: Mode 1 now, migrate cleanly later)

Mode 1 is a **precomputation of the live system, not a different system**. Concretely:

1. **Cache = frozen API responses.** Every JSON file in `cache/` uses the shape the live Cosolvent endpoint would return (the materialization spec already frames the precompute as "two projections" of the same engine, with live-market publication and per-record invalidation). The FE never learns a "demo format."
2. **Scoring lives in one portable place.** The matching extension holds the weighted/slot scoring Cosolvent core can't yet express; its design target is to become a Cosolvent `matching:` block or sidecar (the carried-over "Mode-2 scoring home" decision). No scoring logic in the FE, ever.
3. **Dual-rep data shape from day one.** Even where Mode 1 shows only canonical values, records carry the `raw` slot so L-1 (whole-profile extraction) and L-2 (buyer-side extraction) are flag-flips plus an extraction pass, not migrations. `applies_to` lists and `ai_extraction_enabled` flags are declared per-topic in the descriptor even when `false`.
4. **Knowledge pack export conforms to the Cosolvent admin-API contract** (C0 file now → `cosolvent load-references` later). Depends on the Option-B integration (reference tables in Cosolvent) landing; until then the contract file format is the anchor.
5. **Loop-1 as cached state pairs.** Base/full profile states are exactly what a live clarify loop would produce; Mode 2 replaces the cache lookup with a real LLM turn.
6. **Reciprocity/institutional memory (G-1) and temporal perishability weighting (G-2)** stay out of Mode 1 but their fields exist in the schema (`available_windows`, `needed_by`, `distance.temporal` hooks) — enabling them is configuration.
7. **Watermark, visibility tiers, and reveal gating are enforced in the data layer**, not the FE, so a live backend inherits them.

The BYOK progression in the demo-mode spec (Mode 2 → Mode 3 = `DEMO_MODE` env change) already guarantees the second migration; these seven rules guarantee the first.

---

## 7. Build plan for the shared assets (Wave 1 — before any second topic)

The capacity-exchange build order (exporter → ClientSynth → watermark → ingest → precompute → FE) is unchanged; the additional work is **extracting the reusable layer as each step completes**:

1. **`topic_descriptor.yaml` format** (this repo) — *done; it is in `framework/reference/`.* The expanded per-topic template once planned beside it (a wiki-lite pack skeleton and an alignment-review checklist) was dropped on 2026-12-01: each market has its own repositories, and no template folder is kept here.
2. **Wiki→schema/vocab exporter** (CommonContext fork) — must accept T1 packs, not just full wikis. *Already build-ticket #1 for capacity-exchange; add the tier requirement now, free.*
3. **Generic 7-screen FE template** — the capacity-exchange FE fork, with topic content isolated into design tokens + copy files + the cache JSON contract. *The main new engineering; do it as the capacity-exchange FE is built, not after.*
4. **Watermark, precompute, and materialization specs** — already written topic-agnostically in the capacity-exchange twin's pipeline folder; promote the settled versions into this repository's `framework/` per the [promotion-ledger](../process/promotion-ledger.md) process.
5. **Second topic as generalization test: used machinery** (*The Machine Under the Tarp*): one-off asset sale, provenance-carried value, no recurring programs — it falsifies the most assumptions while staying bilateral. (A grain-trade topic was considered but shares the "recurring commodity flow" shape with capacity-exchange and so tests less.) **Third topic: certification bridge** (*The Certification Bridge*), which introduces n-party compound assembly — see risks, and §9 for what each topic contributes to the methodology.

## 8. Risks and open questions

- **Compound (n-party) assembly is the known ceiling.** The invariant core is bilateral-plus-facilitator-subdeals. *The Certification Bridge* — fractional team assembly — likely needs a deal-model extension (a "compound deal" with multiple supply parties), which should be prototyped in the precompute (cheap) before touching Cosolvent core. As topic #3, its extension design can start during topic #2's build; do not promise the topic in a demo until the precompute prototype works.
- **The exporter is single-point-of-failure.** Every topic flows through wiki→schema/vocab; it's also the first thing built. Budget review time on its output for topic #2 — that's where over-fitting to manufacturing vocabulary will surface.
- **Wiki-lite honesty depends on discipline, not tooling.** Provenance tags are convention; `/wiki-lint`-style checks should be extended to fail a pack whose load-bearing matching vocab is majority `D`/`I` without an explicit sign-off.
- **An earlier US-scoped website mockup** still contradicts the Ontario series until the first playbook-built demo replaces it. Replacing it is the natural "definition of done" for the capacity-exchange build.
- **Settled 2026-12-01: each market lives in its own repositories,** not in a monorepo of demos: one for its wiki and one for its twin, or, for a simple market, the twin's alone with the wiki inside it. Nothing for a market is mirrored into this repository.

---

## 9. Beyond topic #3 — from playbook to generation methodology

The first three topics are not just three demos. Each one is a **gold artifact set** (descriptor → schema → vocab → population spec → cache → FE) that trains the next maturity level of the methodology. The wiki→schema LLM generator was deliberately deferred during the capacity-exchange build precisely because *one hand-authored gold schema is too few to generalize from*; the topic sequence supplies the missing examples.

### 9.1 The maturity ladder

| Level | How a new topic is produced | Unlocked by |
|---|---|---|
| **M0 — hand-authored** | Every artifact written by hand, pipeline proven | Capacity-exchange (done) |
| **M1 — template-instantiated** | Author against `topic_descriptor.yaml` + the shared template; record every place the template had to bend | Topics #2 and #3 (used machinery, certification bridge) |
| **M2 — generator-assisted** | LLM drafts schema/vocab/population-spec from the descriptor + wiki-lite pack, calibrated on the 3 gold examples; human reviews the interpretive layer | ≥3 gold schemas + the M1 "bend log" |
| **M3 — forge** | Descriptor in → Mode-1 demo out, with human gates only at the two judgment points below | M2 proven on a non-manufacturing topic |

**What each topic contributes:** #2 (used machinery) breaks the "recurring capacity flow" assumptions — one-off asset sale, provenance-carried value — while staying bilateral, and becomes gold schema #2, the minimum for starting the generator. #3 (certification bridge) forces the compound-deal extension and becomes gold schema #3, proving the deal model is a parameter rather than a constant.

### 9.2 The two permanent human gates

Full automation is *not* the goal, because of the two-layer schema insight: the reference-metadata layer is mechanical and already auto-derivable, but the **participant/marketplace schema encodes a market hypothesis** — an interpretive leap that no wiki can mechanically supply. The methodology therefore concentrates human judgment at exactly two gates and automates everything between them:

1. **The market-hypothesis gate** — descriptor questions 2–8 (§3): who hides what, what's tradeable, what gates, what facilitators. LLM-drafted, human-owned.
2. **The alignment-review gate** — the §5 step-7 checklist: the anchor story must survive its own demo.

Everything else (vocab derivation, population generation, watermarking, precompute, FE instantiation) is mechanical once the gold examples calibrate it.

### 9.3 Breaking sector overfit: topic #4 must not be manufacturing

The first three topics all share manufacturing's vocabulary and regulatory texture, so an M2 generator trained only on them will overfit. The first "much different application" should change as many of these axes as possible at once:

- **participant kind** (people, not firms), **trust regime** (personal reputation, credentials), **regulator** (professional bodies, privacy law), **facilitator kinds** (background check, credentialing, payroll rather than inspection/logistics).

**Job search / people↔roles matching** has already been named as a deliberately-different stress test, and the marketplace-creation guide's own examples (consulting services, care/caregivers) point the same direction. The choice can wait until topic #3 is underway; the criterion — *maximize axis distance from manufacturing* — should not.

### 9.4 Mode-2 graduation (the "eventually" path)

The methodology covers not just generating demos but promoting one to a live system. Because of the §6 no-backtrack rules, graduation is a checklist, not a rebuild:

1. A **market sponsor** is identified and committed (per the adoption model, the sponsor is what qualifies a real launch).
2. Knowledge pack upgraded **T1 → T2** (wiki-lite → curated compounding wiki; `I`→`W` on load-bearing vocab; feed_probe-style acquisition attached).
3. **L-1/L-2 free-form intake** implemented (whole-profile + buyer-side extraction — the flags and data shapes already exist).
4. **Scoring ported** from the precompute into the Cosolvent `matching:` block or sidecar.
5. **Reference tables landed** in Cosolvent (Option B) and the knowledge pack loaded via `cosolvent load-references`.
6. Synthetic population **cut over** per the watermark-enforced Phase-8 path (production path rejects watermarked records).

### 9.5 The methodology is the curriculum

The methodology's deliverables are exactly the published artifacts a skilled adopter needs to run the playbook without the founder: the topic-descriptor format, the generator tools, the alignment-review checklist, the no-backtrack rules, and three worked gold examples. Building topics #2 and #3 *is* writing that curriculum — provided the "extract the reusable layer as you go" discipline of §7 is kept.
