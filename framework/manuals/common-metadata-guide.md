---
title: Managing Common Metadata Across the Three Engines
status: draft
category: manuals
owner: Mustafa Uzumeri
updated: '2026-11-30'
summary: How one vocabulary stays consistent across CommonContext, ClientSynth and Cosolvent — what derives from what, where drift happens, how to detect it, and which decisions cannot be walked back. v0, reviewed against the engines on 2026-11-29.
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
> **Reviewed against the engines on 2026-11-29** (CommonContext `81826cb`, ClientSynth `38d0d54`,
> Cosolvent `b5d1c79`). The wiki became a direct input to two of the engines on 2026-11-24, so §§1,
> 2, 3 and 7 changed. Where a seam is not usable yet, §7 says what would have to be built.
>
> **Audience: operator.** If you are a sponsor, §8 is the part that concerns you, and it is short.

---

## 0. Why this needs a guide: every failure here is silent

There is no metadata error message in this ecosystem. Consider what actually happens when the three
engines disagree:

- The schema **imports successfully** and generation falls back to generic placeholders.
- The reconciler **resolves a name mismatch with an alias** and reports full coverage.
- An engine **meets a label value it does not know, ignores it, and works one out for itself**, so
  an invented story is filed as citable reference material (§3.4).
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
                          the wiki  ←── the sponsor (sponsor guide)
                              │
        ┌─────────────────────┼───────────────────────────┐
        ▼                     ▼                           ▼
  domain schema        generation contract         reference chunks
  <vertical>_schema    generation_contract.json    generated_refs.jsonl
  (inferred once,      (wiki_compile.py, from      (build_from_inputs.py,
   then edited)         vocabulary, rule,           four labels on every
        │               exemplar, axis pages)       chunk from a page)
        ▼                     ▼                           ▼
  marketplace.yaml      the population              reference_library
  (Cosolvent)           (ClientSynth)               (Cosolvent)
        │                     │                           │
  the fields            what synthetic              what an answer
  participants          participants                may cite
  fill in               actually have
```

**Two things are edited by hand: the wiki, and the domain schema after it is first drawn from the
wiki.** In both twins so far the schema was written by hand from the start. The recipe's intent
(stage 8) is to infer it from the wiki once and own it by hand afterwards. Everything else is
derived, and a derived file that has been hand-edited is a bug with a delayed fuse: the next
re-derivation silently reverts it, or worse, does not and the two diverge permanently.

> **The rule that follows, and it is the whole guide in one line:**
> **Fix drift at the source and re-derive. Never patch the output.**

**Since 2026-11-24 one field's vocabulary can reach the engines by two roads.** One is the domain
schema's `allowed_values`, which become the options in `marketplace.yaml`. The other is vocabulary
pages in the wiki, which become the generation contract's permitted values. Participants would then
fill in a form from one list while the synthetic population is drawn from the other, and nothing
compares them.

**Ruled 2026-11-30:** a check compares the two lists and fails on a difference; neither is generated
from the other. The check is not built. Until it is, treat a difference as drift (§7).

---

## 2. What each consumer wants, and whether the seam is built

The three engines want the *same vocabulary* in different shapes. The seams to Cosolvent are built.
The seams to ClientSynth are built at each end, but are not connected.

| Seam | Wants | Transformation | Built |
|---|---|---|---|
| **→ Cosolvent config** | `marketplace.yaml` field definitions with `options: [...]` | `configgen` — **imports Cosolvent's own `MarketplaceConfig` and uses it as an acceptance oracle**, so "valid" is the actual runtime contract rather than an approximation | 🟢 Yes. Exercised on a second vertical |
| **→ Cosolvent references** | `reference_library` rows with tags and the four page labels | `build_from_inputs.py` → `load-references`, an upsert keyed on each chunk's text | 🟢 Yes, for documents and CommonContext's own wiki. 🔴 Not for a wiki in another repository |
| **→ Cosolvent population** | Ingested profiles, watermark intact | `load-population` + `stamp-population`, **byte-identical canonicalisation asserted across two languages**; a signature or a content-hash watermark | 🟢 Yes |
| **→ ClientSynth vocabulary, rules, examples** | A generation contract, keyed by field name | `wiki_compile.py` → `generation-contract.ts` (`applyContract`) | 🟡 **Both ends built; nothing connects them in a run** |
| **→ ClientSynth field list** | A **flat** field list with `constraints.options` | From Cosolvent's profile-schema descriptor (`export-profile-schema`), ruled 2026-11-30. ClientSynth has the converter; only a test script calls it | 🔴 Open (part of S0-3) |
| **→ ClientSynth export check** | A profile-schema descriptor from Cosolvent | `export-profile-schema`, read by ClientSynth's export page | 🟢 Yes, at export; not used at generation |

The full state, with commits, is in
[`IMPLEMENTATION-STATUS.md`](../integration-contracts/IMPLEMENTATION-STATUS.md). The generation
contract is specified in
[`commoncontext-to-clientsynth.md`](../integration-contracts/commoncontext-to-clientsynth.md).

> **"Contract" now names three different things.** Cosolvent's runbook calls `marketplace.yaml` the
> marketplace's contract. `provision-twin`'s `contract` stage writes profile-schema descriptors.
> CommonContext writes the generation contract. Say which you mean.

### The open seams are the dangerous ones, and not because they are missing

`ClientSynth`'s import route passes `constraints` through untouched. So an imported schema arrives
with `constraints: {}` — and generation proceeds, producing **generic placeholders instead of your
domain's vocabulary.**

> **It does not fail. It succeeds, plausibly, at the wrong thing.** A synthetic machine shop whose
> certifications are placeholder strings looks exactly like one whose certifications are real, and
> the difference is invisible until a domain expert reads a profile closely.

The generation contract, once connected, has the same weakness built in. Its merge writes a
field's `options`, while the generator reads `constraints.options`. A connected contract would
therefore be accepted, merged and reported as applied, and the generator would still use no
vocabulary. The round-trip test between the two repositories checks `options`, so it passes.

This began as roadmap item **S0-3** (the roadmap is not part of the public repository): *"one adapter, not
a build"*. Flatten the nesting, map `allowed_values` → `constraints.options`, and add a round-trip
test that asserts the vocabulary survives. The generation contract replaced the vocabulary half on
2026-11-24. The field list, and a test that follows the vocabulary all the way into the generator,
are still to do. S0-3 stays open, restated (ruled 2026-11-30): connect the contract to a run, write
the options where the generator reads them with that test, and take the field list from Cosolvent's
descriptor.

---

## 3. Where drift actually happens

Four levels, in increasing order of how hard they are to see. The first two examples were found in
this project and fixed at the source; the fourth is live.

### 3.1 Field-name drift — fixed in the twin, left in CommonContext

One concept had three spellings, known since 2026-07-02:

| Spelling | Where |
|---|---|
| `standard_body` | `CommonContext/schemas/manufacturing_metadata_schema.yaml`, and the reference metadata schema (`schemas/reference_metadata_schema.py`) |
| `standards_body` | the manufacturing twin's marketplace schema |
| `standards_bodies` | CommonContext's manufacturing domain schema (`schemas/manufacturing_domain_schema.yaml`) |

The acquisition backlog warned: *"alias or merge **before adding more standards-heavy pages, which
will all hit this field**."* On 2026-09-20 the twin fixed its own end. Its exporter now emits one
field, `standards_body`, and the reconciler's alias was retired
(in its vocabulary reconciler). The other two spellings are still in
CommonContext. A twin that filters reference chunks by standards body and matches participants on
the marketplace field still uses two names for one concept. The
[alternative-route work](../process/alternative-route-acquisition.md)
is standards-heavy, so this sits in its path.

### 3.2 Value drift — the same thing spelled two ways

`machine_make_model` carried *"Akbend ASM140"* in one place and *"Akbend ASM 140-20/4.0"* in another.
A matcher comparing strings sees two different machines.

**The fix is an alias at the source, not a new acquisition** — a distinction worth internalising,
because the instinct on seeing a coverage gap is to go and find another document, and sometimes the
value is already there under a different name. That is how it was fixed, on 2026-09-20: the wiki's
entity page lists its other names in an `aliases:` field, and the twin's reconciler reads them.

### 3.3 The subtlest: aliases that hide drift rather than resolve it

A vocabulary reconciler compares the marketplace's vocabulary with the wiki's and reports, per
field, how many values the wiki backs. It is a genuinely good kind of tool — it *"makes the schema's
W/D/I provenance executable"* — and its report resolves names through a `via` list. As the report
read on 2026-09-06:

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

### 3.4 Label drift — the live example

Since 2026-11-24 every wiki page carries four labels into the engines: who owns the page, how far it
was reviewed, what kind of evidence it is, and what it is for. They are defined in
`CommonContext/schemas/wiki_page_frontmatter.schema.json`. They travel onto every chunk the page
produces. Cosolvent's public `/ask` route leaves out chunks labelled `demo_invented` or
`generation`; its other participant paths do not (see below).

A wiki built with the wiki engine plugin labels its pages in its own words:

| | The wiki engine plugin (a wiki's `wiki.config.yaml`) | CommonContext |
|---|---|---|
| `evidence_class` | Six grades (`controlled-experiment` … `disconfirming`), plus `adjudicated` and `illustration` | `source_backed`, `interpretive`, `demo_invented`, `provisional` |
| An invented story | `type: story` with `reality: imagined` | `type: scenario`, which it treats as demo-invented generation material |

CommonContext ignores a label value outside its own list and derives one from the page's type,
provenance tags and citations. Tested on 2026-11-29 against the manufacturing wiki's 137 pages:

- all 17 story pages fail CommonContext's frontmatter schema, on `evidence_class`;
- the six imagined stories derive `purpose: reference` and `evidence_class: interpretive`, so a
  participant's answer may cite them;
- their own labels (`reality`, `origin`) are not among those that travel onto a chunk, so the
  citation would not say the story was invented.

**Nothing reported an error.** That is the failure §0 describes, and it runs against the owner's
guardrail for constructed stories: shown with their label, and never returned where evidence was
asked for (a ruling recorded in the manufacturing wiki).

**Ruled 2026-11-30:** the two lists are not merged. A mapping is applied when pages are loaded, and
a story's `reality` is carried onto its chunks ([knowledge organization
manual](knowledge-organization-manual.md), section 6). An invented story (a `story` page whose `reality` is anything other than `real`) takes
`demo_invented`, and
Cosolvent is then changed to show it as a labelled illustration, never as evidence. A match story
still passes on only the objection-and-answer pattern (story form, R27). None of this is built, and
Cosolvent does not yet read `reality`.

**The exclusion covers one path (found 2026-11-30).** It is applied in `ask()` only. The AI chat, the
reference Q&A, match story composition and the Deal Brief search the library without it, and the last
two put retrieved text into the participant's document as written (Cosolvent `b5d1c79`; read from
the code, not run). Until that is closed, a `demo_invented` label does not keep a story away from a
participant.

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

Where this stands on 2026-11-29:

- **The engines now test their own seams in CI.** ClientSynth runs its rule, contract and
  population-diversity tests. Cosolvent measures retrieval against a golden set of queries.
- **`wiki_compile.py --check` compiles and reports without writing.** It fails on a page that does
  not compile. It does not compare with the last contract, and the contract carries the date it was
  compiled, so two runs on different days never match byte for byte. A gate that fails when the
  contract would change has to ignore `compiled_at`.
- **No twin runs a vocabulary check in CI.** The capacity-exchange twin has no CI workflow.

Derivation tools should be **re-runnable, deterministic and idempotent** — content-hashed,
byte-stable output, warning rather than crashing on drift. That guarantee is what makes a `--check`
gate trustworthy, and it is why accumulating knowledge is *"add to the wiki, re-run the exporter"*
rather than a migration. The engines moved this way on 2026-11-24. CommonContext caches tagging and
embedding on each chunk's text, and Cosolvent's reference load is an upsert on the same key, so a
re-run pays for and rewrites only what changed.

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
irreversible, and the boundary is the moment the synthetic population is generated (recipe stage 8).

| Change | Before population generation | After |
|---|---|---|
| Rename a field | Re-derive. Free | Invalidates the population **and** any precomputed cache |
| Add a vocabulary value | Re-derive. Free | Existing synthetic participants will never carry it |
| Remove or rename a value | Free | Existing profiles hold a value nothing recognises |
| Change field nesting | Free | Breaks the ingest shape |

**And a generated population cannot simply be edited**, because its watermark — a signature or a
content hash — is asserted byte for byte across two implementations. Editing a profile to fix a
vocabulary value breaks the watermark that makes it verifiable — so the change is not "edit the
file", it is "regenerate", which is the expensive path the architecture deliberately makes rare.

A population does not yet record which generation contract it was drawn from, so a population
generated before a vocabulary page changed cannot be told from one generated after it. Note the
contract's date beside every population you generate until it does.

> **Practical consequence: spend disproportionate care on names and vocabularies before the
> population is generated, and treat the schema as frozen after it.** This is the one place in the
> build where a fifteen-minute conversation genuinely saves a week.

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
6. **Write a label in the reader's list, or map it.** *(Added 2026-11-29 from §3.4; not yet tried.)*
   A label value an engine does not know is dropped without a word, and the engine guesses. Until the
   mapping is built (ruled 2026-11-30), a wiki that feeds the engines should declare CommonContext's four
   labels on any page whose derived labels would be wrong. Every invented story is such a page.

---

## 7. Known gaps, as of 2026-11-29

What would have to be built or decided to close each. "Engine" names the repository the work is in.

| Gap | State | What would close it |
|---|---|---|
| **The participant-safe exclusion covers one path** — `ask()` only; AI chat, reference Q&A, match stories and deal briefs skip it | 🔴 Open | Cosolvent: apply it inside `search_reference_library` by default, with an explicit opt-out for curator tools, before any wiki with stories feeds a library (§3.4). Roadmap S0-13 |
| **Wiki pages do not reach the population.** The generation contract is built at both ends and connected by nothing | 🟡 Open | ClientSynth: accept a contract for a job, write the merged options to `constraints.options`, read the contract's examples, and test the round trip into the generator. Items 1 to 3 of the [contract](../integration-contracts/commoncontext-to-clientsynth.md#to-make-it-actionable) |
| **The schema's field list does not reach ClientSynth** — part of S0-3 | 🔴 Open | ClientSynth: take Cosolvent's profile-schema descriptor when a job is set up (source ruled 2026-11-30). Contract, item 4 |
| **No pages of the four generation types exist**, and the wiki engine plugin does not define them | 🔴 Open | The four types added to the plugin; pages in the twin's market wiki (ruled 2026-11-30, knowledge organization manual, place 3); a curator who writes them. Contract, item 5 |
| **Two roads for one field's vocabulary** — schema `allowed_values` into `marketplace.yaml`, vocabulary pages into the contract | 🔴 Open | A check that compares them and fails on a difference (ruled 2026-11-30, §1) |
| **A wiki in another repository cannot feed the reference library** — `build_from_inputs.py` reads only CommonContext's own `wiki/` | 🔴 Open | CommonContext: an option to embed the pages of a pinned wiki export as they are, without re-ingesting them |
| **The label lists differ** — `evidence_class`, and `story` against `scenario` | 🔴 Open | A mapping applied when pages are embedded, with `reality` carried onto the chunk and story pages not marked `real` mapped to `demo_invented`; then Cosolvent shows them as labelled illustrations (ruled 2026-11-30). Until then, convention 6. Knowledge organization manual, section 6 |
| **`standard_body` / `standards_body` / `standards_bodies`** | 🟡 Fixed in the twin 2026-09-20; two spellings left in CommonContext | One spelling in CommonContext's reference metadata and domain schemas |
| **`machine_make_model` value aliasing** ("Akbend ASM140") | 🟢 Fixed 2026-09-20, at the source | — |
| **Route metadata has no content class** — roadmap **S0-11** | 🔴 Open | CommonContext: a route class in the reference metadata (neither `doc_type` list has one). A route is a *relation*, not a document, so no combination of existing tags expresses it |
| **No vocabulary `--check` in a twin's CI** | 🔴 Open | A CI workflow in the twin running its exporter and reconciler with `--check`; and a contract comparison that ignores `compiled_at` (§4.2) |
| **A population does not record its contract** | 🔴 Open | ClientSynth: copy `contract_version` and `compiled_at` onto the population (§5) |

---

## 8. For sponsors — the short version

Almost none of this is yours. Two things are:

**The values are yours; the names are ours.** You decide that your market distinguishes *mill-turn*
from *5-axis milling*, and what each means. Whether the field holding them is called `processes` or
`process_types` is plumbing — do not spend attention on it, and do not be surprised when it changes.
Once your market's vocabulary is written as pages of its own (§2), you review those pages like any
other, and that review is what makes the population's values yours.

**Some of your decisions are one-way doors.** Adding a vocabulary value is cheap early and expensive
after the synthetic population is generated (§5). So when you are asked *"is that the complete list
of certifications your market recognises?"*, the question is not pedantry — **it is the cheapest it
will ever be to answer.**

---

## 9. How this guide gets better

Same discipline as [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) §10, and for the same reason:
this is generalised from one market, which is a guess.

**What the next twin to use the engines should settle**, since these are the claims here made on one
instance. The second twin, for trades job matching, was built without ClientSynth or CommonContext.
It did not test them.

- Whether the **three-derivation shape** in §1 holds for a domain whose vocabulary is not
  specification-like. Manufacturing has crisp controlled vocabularies; **credentials and
  community-conferred standing may not**, and §5's one-way doors assume enumerable values.
- Whether the **conventions in §6** are sufficient, or merely the ones that happened to fix
  manufacturing's specific collisions.
- Whether the reconciler's coverage metric means anything in a domain where much of the vocabulary is
  legitimately `I` rather than `W`.
- Whether vocabulary pages (§2) are a workable way for a sponsor's curator to own the vocabulary, or
  a second list to keep in step with the schema.

**Record while building**, as §10 of the sponsor guide asks: every drift found, how it was found, and
whether any tool would have caught it. **"Found by accident" is the most valuable entry**, because it
names a missing check. §3.4 was found by running CommonContext's labelling over a plugin-built wiki
by hand. No tool runs that check.

---

## See also

- [`sponsor-wiki-guide.md`](sponsor-wiki-guide.md) — the first guide: where the vocabulary comes from
- [`integration-contracts/`](../integration-contracts/) — the formal specs this guide operates over; when they disagree, the contracts say what the interface *is*. Among them: [`commoncontext-to-clientsynth.md`](../integration-contracts/commoncontext-to-clientsynth.md) and [`IMPLEMENTATION-STATUS.md`](../integration-contracts/IMPLEMENTATION-STATUS.md), what is actually built, surveyed against the engine repos
- [`knowledge-organization-manual.md`](knowledge-organization-manual.md) — where each kind of knowledge lives, and the labels that travel with it (section 6)
- [`../process/alternative-route-acquisition.md`](../process/alternative-route-acquisition.md) — the standards-heavy work that §3.1's drift sits in front of
- The Mode 2 admin manual — standing up the live instance. Not yet published; it will follow once corrected. `Cosolvent/docs/operations-runbook.md` is the engine's own reference for the same work
