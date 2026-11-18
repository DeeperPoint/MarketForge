---
title: Managing Common Metadata Across the Three Engines
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-11-17'
summary: How one vocabulary stays consistent across CommonContext, ClientSynth and Cosolvent — what derives from what, where drift happens, how to detect it, and which decisions cannot be walked back. v0.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Managing Common Metadata Across the Three Engines

**One vocabulary, three consumers, and no error message when they disagree.**

Second in the guide series. The first — [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) — is for the
domain expert who decides *what the words mean*. This one is for whoever stands the market up and has
to keep those words identical in three places that each want them in a different shape.

> **Status: v0**, generalised from one worked market, revised after each twin. Same discipline as the
> sponsor guide §10 — see §9.
>
> **Audience: operator.** If you are a sponsor, §8 is the part that concerns you, and it is short.

---

## 0. Why this needs a guide: every failure here is silent

There is no metadata error message in this ecosystem. Consider what actually happens when the three
engines disagree:

- The schema **imports successfully** and generation falls back to generic placeholders.
- The reconciler **resolves a name mismatch with an alias** and reports full coverage.
- The population **generates**, the marketplace **starts**, the screens **render**.
- You find out when a match that should have happened does not — **and a match that does not happen
  produces no artifact, no log line and no complaint.**

Compare that with a code defect, which announces itself. Metadata drift is the same failure class as
a plausible synthetic population: correct-looking, and nobody in the room can tell.

**So the discipline is detection, not care.** You cannot be careful enough to prevent this; you can
only measure it. §4 is the important section.

---

## 1. One source of truth, three derivations

```
                    domain schema  ←── the wiki (sponsor guide)
                    <vertical>_schema.yaml
                          │
      ┌───────────────────┼────────────────────┐
      ▼                   ▼                    ▼
  marketplace.yaml    population         reference metadata
  (Cosolvent)         constraints        tags
                      (ClientSynth)      (CommonContext → Cosolvent)
      │                   │                    │
  the fields          what synthetic       how documents
  participants        participants         are tagged for
  fill in             actually have        retrieval
```

**The domain schema is the only thing anyone edits.** Everything else is derived, and a derived file
that has been hand-edited is a bug with a delayed fuse: the next re-derivation silently reverts it,
or worse, does not and the two diverge permanently.

> **The rule that follows, and it is the whole guide in one line:**
> **Fix drift at the source and re-derive. Never patch the output.**

---

## 2. What each consumer wants, and whether the seam is built

The three engines want the *same vocabulary* in three different shapes. Two of the three
transformations exist; one does not.

| Seam | Wants | Transformation | Built |
|---|---|---|---|
| **→ Cosolvent config** | `marketplace.yaml` field definitions with `options: [...]` | `configgen` — **imports Cosolvent's own `MarketplaceConfig` and uses it as an acceptance oracle**, so "valid" is the actual runtime contract rather than an approximation | 🟢 Yes. Exercised on a second vertical |
| **→ Cosolvent references** | `reference_library` rows with tag metadata | `export_references.py` → `load_references.py`, idempotent per source document | 🟢 Yes |
| **→ Cosolvent population** | Ingested profiles, watermark intact | `load_population.py` + `stamp_population.py`, **byte-identical canonicalisation asserted across two languages** | 🟢 Yes |
| **→ ClientSynth** | A **flat** field list with `constraints.options` as a JSON-schema enum | CommonContext emits **entity-nested** structure with `allowed_values`. **The translation does not exist** | 🟡 **Both ends built, no adapter** |

### The open seam is the dangerous one, and not because it is missing

`ClientSynth`'s import route passes `constraints` through untouched. So an imported schema arrives
with `constraints: {}` — and generation proceeds, producing **generic placeholders instead of your
domain's vocabulary.**

> **It does not fail. It succeeds, plausibly, at the wrong thing.** A synthetic machine shop whose
> certifications are placeholder strings looks exactly like one whose certifications are real, and
> the difference is invisible until a domain expert reads a profile closely.

This is roadmap item **S0-3** (the roadmap is not part of the public repository), and it is *"one adapter, not a build"* — flatten the nesting, map
`allowed_values` → `constraints.options`, add a round-trip test that asserts the vocabulary survives.

---

## 3. Where drift actually happens

Three levels, in increasing order of how hard they are to see.

### 3.1 Field-name drift — the live example

**One concept in this project currently has three spellings**, and it has been known since
2026-07-02:

| Spelling | Where |
|---|---|
| `standard_body` | `CommonContext/schemas/manufacturing_metadata_schema.yaml` |
| `standards_body` | the manufacturing twin's domain schema |
| `standards_bodies` | referenced in that same file's own provenance comment |

The acquisition backlog flagged it with a specific warning — *"alias or merge **before adding more
standards-heavy pages, which will all hit this field**."* It is still open, and the
[alternative-route work](../process/alternative-route-acquisition.md) is **entirely standards-heavy**.
This drift sits directly in the path of the next thing to be built.

### 3.2 Value drift — the same thing spelled two ways

`machine_make_model` carries *"Akbend ASM140"* in one place and *"Akbend ASM 140-20/4.0"* in another.
A matcher comparing strings sees two different machines.

**The fix is an alias at the source, not a new acquisition** — a distinction worth internalising,
because the instinct on seeing a coverage gap is to go and find another document, and sometimes the
value is already there under a different name.

### 3.3 The subtlest: aliases that hide drift rather than resolve it

A vocabulary reconciler compares the marketplace's vocabulary with the wiki's and reports, per
field, how many values the wiki backs. It is a genuinely good kind of tool — it *"makes the schema's
W/D/I provenance executable"* — and its report resolves names through a `via` list:

```
## `standards_body` - wiki-backed 6/6 | via `standards_body`, `standard_body`
## `export_status`  - wiki-backed 3/3 | via `export_control_regime`
## `materials_handled` - wiki-backed 8/8 | via `material_designation`, `material_class`
```

**All three read as success. They are three different situations:**

| Row | What it really is |
|---|---|
| `standards_body` via `standards_body`, `standard_body` | **Drift**, papered over by an alias |
| `export_status` via `export_control_regime` | A **deliberate rename** between layers — fine, if intended |
| `materials_handled` via `material_designation`, `material_class` | A legitimate **abstraction** over two wiki fields |

> **The `via` column is the drift map, and the tool that resolves drift is also the tool that
> conceals it.** Read it every time. Any entry where a marketplace field name differs from its wiki
> source name is one of those three things, and **the report cannot tell you which.** Only you can.

---

## 4. Detecting drift

### 4.1 Run the reconciler and read the `via` column

Run a vocabulary reconciler over your twin: a script that reads the marketplace vocabulary and the
wiki's, and reports coverage per field and the alias path for each. No general-purpose one is
published yet; each twin so far has carried its own.

**Two numbers matter, and the headline is the less useful one.** Coverage tells you how much
vocabulary has wiki backing. The `via` column tells you whether the names still agree. A wiki can go
*up* in coverage while drifting *worse*, because each new alias raises the percentage.

### 4.2 Use `--check` in CI, not just by hand

Give the step that derives the marketplace vocabulary from the wiki a `--check` mode that **exits
non-zero if the output would change**, and run it in CI. That converts "someone remembers to
re-derive" into a build failure.

Derivation tools should be **re-runnable, deterministic and idempotent** — content-hashed,
byte-stable output, warning rather than crashing on drift. That guarantee is what makes a `--check`
gate trustworthy, and it is why accumulating knowledge is *"add to the wiki, re-run the exporter"*
rather than a migration.

### 4.3 Interpret gaps honestly

A `GAP` is not automatically a defect:

```
## `machine_type` - wiki-backed 0/5 | via _(no wiki source - src D/I by design)_
   GAP: vertical_machining_center, horizontal_machining_center, mill_turn, cnc_lathe, wire_edm
```

That is marked **`src: D/I` by design** — invented or interpretive, consciously. **A conscious gap is
a decision; an unnoticed gap is a defect**, and the provenance tags are what separates them. The
release checklist asks the question directly: every `D`/`I` element that is load-bearing for matching
has been consciously accepted or upgraded to `W`.

---

## 5. One-way doors — what you cannot walk back

**Provisioning runs once.** That single fact makes some metadata changes cheap and others
irreversible, and the boundary is Phase 4.

| Change | Before population generation | After |
|---|---|---|
| Rename a field | Re-derive. Free | Invalidates the population **and** any precomputed cache |
| Add a vocabulary value | Re-derive. Free | Existing synthetic participants will never carry it |
| Remove or rename a value | Free | Existing profiles hold a value nothing recognises |
| Change field nesting | Free | Breaks the ingest shape |

**And a generated population cannot simply be edited**, because the watermark is asserted as
byte-identical across two implementations. Editing a profile to fix a vocabulary value breaks the
signature that makes it verifiable — so the change is not "edit the file", it is "regenerate", which
is the expensive path the architecture deliberately makes rare.

> **Practical consequence: spend disproportionate care on names and vocabularies before Phase 4, and
> treat the schema as frozen after it.** This is the one place in the build where a fifteen-minute
> conversation genuinely saves a week.

---

## 6. Conventions that prevent drift

Cheap, and each one closes a failure seen in this project:

1. **Name the field for what it holds, and pick a number.** `standards_body` or `standard_body` —
   either is fine, *both* is not. Plural for a field holding a list; singular for one value; then
   never revisit it.
2. **Rename at the source, never downstream.** A rename applied to a derived file is reverted by the
   next derivation, or diverges permanently. Change the domain schema and re-derive.
3. **An alias is a migration step, not a resting place.** Adding one to make a reconciler report green
   is legitimate *while you migrate*. Leaving it there means the report is now measuring your alias
   list rather than your vocabulary. **Give every alias an expiry.**
4. **Never hand-edit a generated file.** `vocab.generated.yaml` says so in its name. Deliberate
   departures belong in the overrides overlay — a staging pen, with the intent to promote upstream.
5. **Tag provenance on every element** — `W` wiki-backed, `D` demo-invented, `I` interpretive. This is
   what makes §4.3's distinction between a decision and a defect possible at all.

---

## 7. Known gaps, as of 2026-09-06

| Gap | State |
|---|---|
| **CommonContext → ClientSynth adapter** — flatten nesting, map `allowed_values` → `constraints.options`, round-trip test | 🔴 Open. Roadmap **S0-3**. Until it lands, wiki-derived vocabulary does not reach the population |
| **`standard_body` / `standards_body` / `standards_bodies`** | 🔴 Open since 2026-07-02, resolved by alias, directly in the path of the route work |
| **`machine_make_model` value aliasing** ("Akbend ASM140") | 🔴 Open. A reconciler alias, not an acquisition |
| **Route metadata has no content class** | 🔴 Roadmap **S0-11**. A route is a *relation*, not a document, so no combination of existing tags expresses it |
| **No `--check` gate in CI** | 🔴 The tooling supports it; nothing enforces it |

---

## 8. For sponsors — the short version

Almost none of this is yours. Two things are:

**The values are yours; the names are ours.** You decide that your market distinguishes *mill-turn*
from *5-axis milling*, and what each means. Whether the field holding them is called `processes` or
`process_types` is plumbing — do not spend attention on it, and do not be surprised when it changes.

**Some of your decisions are one-way doors.** Adding a vocabulary value is cheap early and expensive
after the synthetic population is generated (§5). So when you are asked *"is that the complete list
of certifications your market recognises?"*, the question is not pedantry — **it is the cheapest it
will ever be to answer.**

---

## 9. How this guide gets better

Same discipline as [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) §10, and for the same reason:
this is generalised from one market, which is a guess.

**What twin #2 should settle**, since these are the claims here made on one instance:

- Whether the **three-derivation shape** in §1 holds for a domain whose vocabulary is not
  specification-like. Manufacturing has crisp controlled vocabularies; **credentials and
  community-conferred standing may not**, and §5's one-way doors assume enumerable values.
- Whether the **conventions in §6** are sufficient, or merely the ones that happened to fix
  manufacturing's specific collisions.
- Whether the reconciler's coverage metric means anything in a domain where much of the vocabulary is
  legitimately `I` rather than `W`.

**Record while building**, as §10 of the sponsor guide asks: every drift found, how it was found, and
whether any tool would have caught it. **"Found by accident" is the most valuable entry**, because it
names a missing check.

---

## See also

- [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) — the first guide: where the vocabulary comes from
- [`../integration-contracts/`](../integration-contracts/) — the formal specs this guide operates over; when they disagree, the contracts say what the interface *is*
- [`../integration-contracts/IMPLEMENTATION-STATUS.md`](../integration-contracts/IMPLEMENTATION-STATUS.md) — what is actually built, surveyed against the engine repos
- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the standards-heavy work that §3.1's drift sits in front of
- The Mode 2 admin manual — standing up the live instance. Not yet published; it will follow once corrected
