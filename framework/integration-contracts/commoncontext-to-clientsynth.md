---
title: 'CommonContext -> ClientSynth — Integration Contract'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-09-02'
summary: 'Contract for CommonContext supplying domain schema and vocabulary to ClientSynth.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# CommonContext → ClientSynth — Integration Contract

> **Status:** Designed ✅ | Built 🟡 **Both ends built; the adapter is not — verified 2026-09-02**  
> **Priority:** Critical — still the last open edge, but **narrower than "missing"**. CommonContext
> emits vocabulary as `allowed_values`; ClientSynth enforces it from `constraints.options` as a
> JSON-schema `enum`; its import route passes `constraints` through untouched. Absent is the
> translation: **flatten the entity-nested schema to a flat field list, and map `allowed_values` →
> `constraints.options`**, plus a round-trip test that the vocabulary survives. Until then an
> imported schema arrives with `constraints: {}` and generates **exactly the generic placeholders
> below** — silently, and plausibly. One adapter, not a build. See
> [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md).

---

## What This Contract Enables

Without this connector, ClientSynth generates synthetic participants using generic placeholder values ("Grain Exporter A", "Grade: Medium"). With this connector, synthetic participants use real-world terminology extracted from the domain knowledge — grade names, contract types, corridor names, unit conventions — making the synthetic population genuinely domain-believable.

---

## The Problem

ClientSynth's generation prompts are currently schema-driven but vocabulary-agnostic. A synthetic grain exporter might have:

```json
"preferred_grades": ["Grade 1", "Grade 2"]     // Generic — not believable
```

When it should have:

```json
"preferred_grades": ["CWRS 1", "CWAD 2"]       // From GAFTA/CGC vocabulary
```

The domain vocabulary lives in `<vertical>_schema.yaml` (CommonContext output). The fix is to pass it to ClientSynth at generation time.

---

## Interface Specification

### Input to ClientSynth (from CommonContext)

A **vocabulary constraints file**, extracted from the domain schema, passed to ClientSynth before generation:

```yaml
# grain_trade_vocab.yaml
# Derived from: grain_trade_schema.yaml
# Purpose: constrain ClientSynth generation vocabulary

vertical: prairie-grain

vocabulary_constraints:
  - field: preferred_grades
    participant_types: [grain_exporter, mill_processor]
    values:
      - CWRS 1     # Canada Western Red Spring, No. 1
      - CWRS 2
      - CWAD 1     # Canada Western Amber Durum, No. 1
      - CWAD 2
      - CWSWS      # Canada Western Soft White Spring
    values_source: "Canadian Grain Commission grading table, December 2024"

  - field: contract_preferences
    participant_types: [grain_exporter, mill_processor]
    values:
      - GAFTA 27
      - GAFTA 49
      - spot
      - forward_fixed
      - forward_basis
    values_source: "GAFTA Contract Reference List"

  - field: export_corridors
    participant_types: [grain_exporter]
    values:
      - Thunder Bay
      - Vancouver
      - Churchill
      - Prince Rupert
    values_source: "Canada Grains Council corridor report"

  - field: province
    participant_types: [grain_exporter, mill_processor]
    values: [SK, AB, MB]

  # ... additional fields
```

### How ClientSynth Uses It

1. Before generation, ClientSynth reads the vocabulary constraints file
2. For each profile field that has a constraint, the generation prompt is augmented:

```
Generate a realistic grain exporter profile. 
Use ONLY the following vocabulary for each field:
  preferred_grades: [CWRS 1, CWRS 2, CWAD 1, CWAD 2, CWSWS]
  contract_preferences: [GAFTA 27, GAFTA 49, spot, forward_fixed, forward_basis]
  export_corridors: [Thunder Bay, Vancouver, Churchill, Prince Rupert]
  province: [SK, AB, MB]
```

3. ClientSynth may mix constrained and unconstrained fields — only the fields in the vocabulary constraints file are locked to real-world values; free-text fields (business name, notes) are still LLM-generated.

---

## Delivery Mechanism

**Preferred (first implementation):** File-based.
- CommonContext exports `<vertical>_vocab.yaml` alongside `<vertical>_schema.yaml`
- Both files are committed to `verticals/<slug>/schemas/` in MarketForge
- ClientSynth reads the vocab file from disk before generating the population

**Future:** API-based, where ClientSynth calls a CommonContext endpoint to fetch the vocabulary for a given vertical.

---

## Open Questions

1. **What is the minimum vocabulary size to produce believable profiles?**
   - Hypothesis: 5–8 constrained fields per participant type are sufficient. The remaining fields can be LLM-generated with the domain name + participant type as context.
   - Validate on the first vertical (prairie-grain) before specifying a requirement.

2. **How are multi-value field distributions specified?**
   - Some fields should not be uniformly distributed (e.g., 60% of exporters should prefer Thunder Bay, not equal split across corridors).
   - Proposed: add an optional `distribution` key to each field in the vocab file, with normalized weights.

3. **What happens when the vocabulary is updated?**
   - The synthetic population should be re-generated if the vocabulary materially changes. Mark the population file's `schema_version` field so the mismatch is detectable.
