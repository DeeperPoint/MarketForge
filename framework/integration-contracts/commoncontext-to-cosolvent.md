---
title: 'CommonContext -> Cosolvent — Integration Contract'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-09-02'
summary: 'Data contract for loading CommonContext knowledge chunks into the Cosolvent reference library.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# CommonContext → Cosolvent — Integration Contract

> **Status:** Designed ✅ | Built 🟢 **Yes — verified 2026-09-02**  
> **Evidence:** `Cosolvent/backend/configgen/` (schema → `marketplace.yaml`, using the real
> `MarketplaceConfig` as an acceptance oracle, exercised on grain by `tests/test_grain.py`) and
> `backend/cli/load_references.py` (reference-library JSONL → `reference_library`, idempotent per
> source document). **No longer blocks Phase 5 assembly.** See
> [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md).

---

## What This Contract Enables

CommonContext produces two outputs that Cosolvent consumes:
1. **Domain schema** (`<vertical>_schema.yaml`) → drives Cosolvent's `marketplace.yaml` configuration
2. **Reference library** (chunked, embedded, metadata-tagged documents) → loads into Cosolvent's `reference_library` table

---

## 1. Domain Schema → Marketplace Configuration

### Input (CommonContext produces)

```yaml
# <vertical>_schema.yaml — top-level structure
vertical: prairie-grain
participant_types:
  - name: grain_exporter
    description: ...
    required_fields: [...]
    optional_fields: [...]
  - name: mill_processor
    ...
product_attributes:
  - name: grade
    vocabulary: [CWRS 1, CWRS 2, CWAD 1, ...]
  ...
deal_parameters:
  - name: contract_type
    vocabulary: [GAFTA 27, spot, forward, ...]
  ...
geographic_scope:
  jurisdictions: [CA-SK, CA-AB, CA-MB]
  corridors: [...]
```

### Output (Cosolvent `marketplace.yaml` receives)

```yaml
# marketplace.yaml — derived from domain schema
marketplace:
  name: "Prairie Grain Trade"
  vertical: prairie-grain
participant_types:
  - type_id: grain_exporter
    display_name: "Grain Exporter"
    profile_schema:
      # Field definitions derived from schema.required_fields + optional_fields
      ...
matching:
  prompt_template: "matching-prompts/<vertical>/buyer-seller.txt"
  # Matching dimensions derived from schema.product_attributes
  dimensions: [grade, moisture, quantity, delivery_window, contract_type]
  ...
```

### Transformation logic (to be built)
- The CommonContext → Cosolvent connector reads the domain schema and generates a `marketplace.yaml` draft
- Human reviews and approves the generated config (Schema review in Phase 3)
- Output is placed in the vertical's code repo as the Cosolvent deployment config

---

## 2. Reference Library → Cosolvent Table

### CommonContext output format (to be specified)

Each document chunk is exported as a record with:
- `chunk_id` (UUID)
- `source_doc_id` (UUID, traceable to provenance record)
- `text` (plain text chunk)
- `embedding` (vector — pgvector compatible)
- `metadata` (JSON) containing at minimum:
  - `document_type` (regulation / contract / quality_standard / procedure / ...)
  - `jurisdiction` (ISO 3166-2)
  - `organization` (source org)
  - `date_issued` (ISO 8601)
  - `vertical` (slug)

### Cosolvent `reference_library` table structure

```sql
CREATE TABLE reference_library (
  id UUID PRIMARY KEY,
  source_doc_id UUID NOT NULL,
  vertical VARCHAR(64) NOT NULL,
  chunk_text TEXT NOT NULL,
  embedding VECTOR(1536),  -- pgvector
  metadata JSONB,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX ON reference_library USING ivfflat (embedding vector_cosine_ops);
CREATE INDEX ON reference_library USING GIN (metadata);
```

### Metadata-filtered search (required pattern)

```sql
SELECT chunk_text, metadata
FROM reference_library
WHERE vertical = $1
  AND metadata->>'document_type' = ANY($2::text[])
  AND metadata->>'jurisdiction' = ANY($3::text[])
ORDER BY embedding <-> $4   -- semantic distance
LIMIT 5;
```

---

## Open Questions

1. Should CommonContext export embeddings directly, or should Cosolvent re-embed on ingestion?
   - **Preference:** CommonContext exports pre-computed embeddings to avoid re-computation cost. Cosolvent verifies the model matches its configured encoder.

2. What is the chunk size standard?
   - **Preference:** 250–400 tokens per chunk, with 50-token overlap. Configurable per vertical via CommonContext ingestion settings.

3. How are reference library updates handled after Phase 5?
   - **Preference:** Incremental — new documents are appended; re-chunking of an existing document replaces its chunks by `source_doc_id`.
