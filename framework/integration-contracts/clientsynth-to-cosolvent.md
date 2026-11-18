---
title: 'ClientSynth -> Cosolvent — Integration Contract'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-09-02'
summary: 'Data contract for exporting ClientSynth synthetic profiles into Cosolvent.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# ClientSynth → Cosolvent — Integration Contract

> **Status:** Designed ✅ | Built 🟢 **Yes — verified 2026-09-02**  
> **Evidence:** `Cosolvent/backend/cli/load_population.py` + `stamp_population.py` + HTTP ingest
> routes. Commits of 2026-08-16 ingest a real ClientSynth population end to end, assert
> byte-identical canonicalisation with ClientSynth, and assert the HTTP routes enforce the same
> boundary. **No longer blocks Phase 5 population load.** See
> [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md).

---

## What This Contract Enables

ClientSynth generates a synthetic population conforming to the domain schema. Cosolvent ingests this population as participant records and generates profile embeddings for semantic matching.

---

## ClientSynth Export Format

### `population.json` (flat array of participant records)

```json
[
  {
    "participant_id": "cs-0001",
    "type": "grain_exporter",
    "is_synthetic": true,
    "generation_params": {
      "schema_version": "1.0",
      "vocab_source": "grain_trade_schema.yaml",
      "generation_date": "2026-04-18"
    },
    "profile": {
      "business_name": "Westfield Grain Co.",
      "province": "SK",
      "annual_volume_mt": 12000,
      "preferred_grades": ["CWRS 1", "CWRS 2"],
      "export_corridors": ["Thunder Bay", "Vancouver"],
      "contract_preferences": ["GAFTA 27", "spot"],
      "languages": ["English"]
    }
  }
]
```

### `population_metadata.json`

```json
{
  "vertical": "prairie-grain",
  "schema_version": "1.0",
  "generation_date": "2026-04-18",
  "total_count": 75,
  "type_breakdown": {
    "grain_exporter": 20,
    "mill_processor": 20,
    "shipping_provider": 15,
    "inspector": 10,
    "trade_finance": 10
  },
  "is_synthetic": true,
  "clientsynth_version": "0.x.x"
}
```

---

## Cosolvent Ingestion

### `participants` table structure

```sql
CREATE TABLE participants (
  id UUID PRIMARY KEY,
  external_id VARCHAR(64),       -- cs-0001, etc.
  vertical VARCHAR(64) NOT NULL,
  participant_type VARCHAR(64) NOT NULL,
  is_synthetic BOOLEAN DEFAULT TRUE,
  profile JSONB NOT NULL,
  embedding VECTOR(1536),        -- pgvector, generated on ingest
  generated_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX ON participants USING ivfflat (embedding vector_cosine_ops);
CREATE INDEX ON participants USING GIN (profile);
CREATE INDEX ON participants (vertical, participant_type, is_synthetic);
```

### Ingestion pipeline (Phase 5 assembly step)

1. Load `population.json`
2. Validate each record against the domain schema's participant_type field definitions
3. For each record, generate embedding from `profile` (serialized as text using field labels from domain schema)
4. Upsert into `participants` table (idempotent — re-runnable)
5. Verify embedding index health

---

## Phase 8 Clean Cutover

At Phase 8, the clean cutover requires:

```sql
-- Archive synthetic data before cutover
CREATE TABLE participants_synthetic_archive AS
SELECT * FROM participants WHERE is_synthetic = TRUE;

-- Remove synthetic records from production
DELETE FROM participants WHERE is_synthetic = TRUE;

-- Verify: production instance has zero participants
SELECT COUNT(*) FROM participants;  -- Must return 0
```

The production instance starts with zero participants. Sponsor recruits real participants who self-register.

---

## Open Questions

1. **File-based (C0) vs. API-based ingestion?**
   - C0: ClientSynth writes `population.json` to disk; Cosolvent reads it via a CLI import command.
   - C1: ClientSynth POSTs to a Cosolvent ingestion API endpoint.
   - **Preference:** C0 for the first vertical (simpler), C1 as a roadmap item once the format is stable.

2. **Who generates the embeddings?**
   - **Preference:** Cosolvent generates embeddings on ingest, using its configured encoder. ClientSynth exports plain profile data only. This avoids encoder version drift.

3. **How is the `is_synthetic` flag enforced at Phase 8?**
   - All ClientSynth-generated records carry `is_synthetic: true` in both the JSON and the DB field.
   - The clean cutover script is the authoritative procedure — see "Phase 8 Clean Cutover" above (the roadmap that describes Phase 8 in full is not published).
