<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# MarketForge — Integration Contracts

These documents specify the data interfaces between the three MarketForge tools: CommonContext, ClientSynth, and Cosolvent. Every vertical's Track 2 implementation must satisfy these contracts. Vertical-specific field names and vocabularies are supplied by the domain schema, but the structural interface is fixed here.

---

## The Integration Triangle

```
     CommonContext
            ╱           ╲
    domain schema    reference library
     + vocabulary      + metadata
          ╱                 ╲
   ClientSynth ────────── Cosolvent
     synthetic          marketplace
     population ──────► instance
```

## Contracts

| File | Interface | What it enables |
|---|---|---|
| [`commoncontext-to-cosolvent.md`](commoncontext-to-cosolvent.md) | CommonContext → Cosolvent | Domain schema drives marketplace configuration; reference library loads into `reference_library` table with metadata-filtered vector search |
| [`clientsynth-to-cosolvent.md`](clientsynth-to-cosolvent.md) | ClientSynth → Cosolvent | Synthetic participant JSON/YAML exports ingested into Cosolvent participant tables with properly structured JSONB profiles |
| [`commoncontext-to-clientsynth.md`](commoncontext-to-clientsynth.md) | CommonContext → ClientSynth | Domain schema vocabulary constrains ClientSynth generation — synthetic participants use real-world terminology (GAFTA grades, machine model names, etc.) rather than generic placeholders |

## Status

| Contract | Designed | Built |
|---|---|---|
| CommonContext → Cosolvent (domain schema → marketplace.yaml) | ✅ | ✅ `configgen` — see [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md) |
| CommonContext → Cosolvent (reference library → `reference_library`) | ✅ | ✅ verified live — see [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md) |
| ClientSynth → Cosolvent | ✅ | ✅ **built** — population ingest + HTTP routes, byte-identical canonicalisation asserted 2026-08-16 |
| CommonContext → ClientSynth | ✅ | 🟡 **both ends built, adapter is not** — `allowed_values` → `constraints.options` is unmapped |

See [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md) for what is actually built/verified.

---

## ⚠️ Terminology — "Knowledge Slot" and the retired `KS` abbreviation

Three different things have carried this name. **Two are live and one is dead**, and the dead one is
the reason these files were renamed on **2026-09-07** from `ks-to-*` / `cs-to-*` to the engines'
actual names.

| | What it means | State |
|---|---|---|
| **Knowledge Slot** — the Cosolvent slot | One of Cosolvent's five architectural *slots*: the **sponsor-curated reference library** (`reference_library` table) and the participant-facing domain Q&A over it. Distinct from the **Context Slot**, which holds participant-supplied documents — *the two never mix in retrieval* | 🟢 **LIVE.** Cosolvent `FEATURES.md`, `Cosolvent-ROADMAP.md` §16.2, the `reference_library` migration comment, and the shipped `app/modules/knowledge/` module. **Not deprecated** |
| **KnowledgeSlot** — the engine | The old **product name of CommonContext**. It was named after the slot it fills, then renamed (`edf444c`, *"refactor: rename KnowledgeSlot to CommonContext"*, 2026-08-11) — the third name for this component, after `AIKnowledgeSlotCuration` | ⛔ **DEAD.** Do not use. It is **CommonContext** |
| **"knowledge-slots"** — profile completeness | A misnomer that appeared in one promotion-ledger row for *controlled incompleteness* — deliberately blank profile fields and the Loop-1 *"answer the question → score jumps"* mechanic. **Nothing to do with the reference library**, and its stated core home pointed at this contract, which says nothing about onboarding or completeness | ⛔ **RENAMED 2026-09-07** to *Profile completeness*, here and in the two documents that echoed it |

> **Why `KS` had to go rather than just being expanded.** The abbreviation is unreadable precisely
> because the first two rows above are different things that shared a name: the engine was named
> after the slot, the engine was renamed, and the slot kept the name. So `KS →` could mean either,
> and a reader had no way to tell. This is the same hazard
> [`common-metadata-guide.md`](../manuals/common-metadata-guide.md) §3.1 names for
> `standard_body` / `standards_body` — one concept, several spellings — applied to a component that
> has now been renamed twice.
>
> **The rule going forward: spell the engines out.** `CommonContext`, `ClientSynth`, `Cosolvent`.
> No two-letter codes; there is nothing to gain and a third rename is not unlikely.
>
> **Keep "Knowledge Slot" for the first row only**, and qualify it on first use — *"the Knowledge
> Slot (the reference library and the Q&A over it)"* — because Cosolvent's own code and roadmap use
> the term, and renaming it here would desynchronise MarketForge from the engine.
