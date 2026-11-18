---
title: 'Integration Contracts — Implementation Status'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-09-02'
summary: What each integration contract actually has built, verified by direct survey of the engine repos.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Integration Contracts — Implementation Status

> **Method:** direct survey of `Cosolvent`, `ClientSynth` and `CommonContext` working trees,
> **2026-09-02**. This document records what is **built**, with the file or commit that proves it.
> [`README.md`](README.md) links here for exactly this; the file it pointed at had never been
> committed, so three links were dead.
>
> **The contracts themselves say what the interface *is*. This says what exists.** When they
> disagree, this file is closer to the code and wins on fact; the contract wins on intent.

## Summary

| Contract | Built | One line |
|---|---|---|
| **CommonContext → Cosolvent** (domain schema → `marketplace.yaml`) | 🟢 **Yes** | `configgen`, validated against the real `MarketplaceConfig` |
| **CommonContext → Cosolvent** (reference library → `reference_library`) | 🟢 **Yes** | `cli/load_references.py`, idempotent per source document |
| **ClientSynth → Cosolvent** (population export → ingest) | 🟢 **Yes** | `cli/load_population.py` + HTTP routes, byte-identical canonicalisation asserted |
| **CommonContext → ClientSynth** (schema vocabulary → generation) | 🟡 **Both ends; no adapter** | One field mapping and a round-trip test away |

---

## CommonContext → Cosolvent — 🟢 built

**Domain schema → `marketplace.yaml`.** `Cosolvent/backend/configgen/`, whose README states the
guarantee that makes it trustworthy:

> It **imports Cosolvent's `app.core.marketplace_config.MarketplaceConfig`** and uses it as an
> acceptance oracle: it never emits a config that doesn't deserialize and pass `cross_validate`.
> So "valid" is not approximated — it's the actual runtime contract.

Exercised on a second vertical: `backend/configgen/tests/test_grain.py`, against
`CommonContext/schemas/grain_trade_schema.yaml`. Available standalone or as the CLI subcommand
`generate-config`.

**Reference library → `reference_library`.** `Cosolvent/backend/cli/load_references.py` — reads a
JSONL of CommonContext ingestion records and bulk-loads them, **idempotent per source document**.
CommonContext produces the matching side with `export_references.py` and `seed_reference_library.py`.

**This no longer blocks Phase 5 assembly.**

## ClientSynth → Cosolvent — 🟢 built

`Cosolvent/backend/cli/load_population.py` and `stamp_population.py`, plus HTTP ingest routes
(`feature/population-ingest-api`, merged 2026-08-16). The commits of that date are the evidence, and
they test the seam rather than each side alone:

- *"ingest a real ClientSynth population end to end"*
- *"assert byte-identical canonicalisation with ClientSynth"* — the cross-language conformance that
  makes the watermark verifiable rather than merely computed
- *"assert the HTTP routes enforce the same boundary"* — the file path and the HTTP path cannot drift

ClientSynth's side merged the same day: `feature/cosolvent-population-export`.

**This no longer blocks Phase 5 population load.** The 2026-07-21 ecosystem assessment's claim that
the watermark was *"implemented on neither side"* was overtaken by this work.

## CommonContext → ClientSynth — 🟡 both ends built, the adapter is not

**This is the last open edge, and it is much narrower than "the critical missing connector."**
Each end is built and correct on its own terms:

| Side | What exists |
|---|---|
| **CommonContext emits vocabulary** | `allowed_values` (and `type: enum`) per field, in `schemas/grain_trade_schema.yaml`, `machinery_trade_schema.yaml`, `manufacturing_domain_schema.yaml` |
| **ClientSynth enforces vocabulary** | `lib/ai-generator.ts` → `jsonSchemaForField()` maps `field.constraints.options` onto a JSON-schema `enum` (an array of enums for multi-valued types). Its own comment: *"`enum` is what actually prevents out-of-vocabulary values."* |
| **ClientSynth accepts a schema** | `app/api/v1/schemas/import/route.ts` passes constraints through verbatim — `constraints: field.constraints || {}` |

**What is missing is the translation between them**, and it is two mechanical steps:

1. **Flatten.** CommonContext's schema is nested by entity — `goods:`, `quantity:`, `pricing:`,
   `brokerage:`, each with its own `fields:`. ClientSynth's import expects a flat
   `schema_definition.fields` array.
2. **Map.** `allowed_values` → `constraints.options`. Nothing performs this, and **no conformance
   test asserts that a CommonContext schema reaches ClientSynth with its vocabulary intact.**

> ### Why this matters more than a 🟡 suggests
>
> The import route succeeds either way. Without step 2 the fields arrive with `constraints: {}`,
> the generator has no `enum` to emit, and generation falls back to **exactly the generic
> placeholders this contract was written to prevent** — `"Grade 1"`, `"Grain Exporter A"`. It fails
> silently, and it fails *plausibly*, which is the worst failure mode for synthetic data: a
> population that looks fine and is not domain-believable.
>
> The fix is one adapter and one round-trip test. Given the cross-language conformance test already
> written for the watermark on the ClientSynth → Cosolvent edge, **that is the model to copy here.**

---

## What this does not cover

**Scoring is not an integration contract, but it was the ecosystem's pivotal gap and it is now
closed.** The earlier ecosystem survey (2026-07-21) recorded that Cosolvent could not host
the weighted/slot/gate scoring, that it lived only in the manufacturing twin's Mode-1 precompute script,
and that this blocked live matching for *every* vertical.

Built since: `Cosolvent/backend/app/core/marketplace_config.py` defines `MatchProfile` —
`vector_weight`, weighted `slots` (each with a comparator), `hard_gates`, and a validator enforcing
that the weights sum to 1.0 — consumed by `app/modules/discovery/matching.py` as a *"config-driven
weighted-slot + hard-gate model"*, which returns gate failures **flagged rather than dropped** so
that "why gated out" stays visible.

This is the mechanism/policy razor landing correctly: the engine holds the mechanism,
`marketplace.yaml` holds the weights. It is what makes "the engines are canonical, everything else is
the application owner's" a boundary that can actually hold — had scoring stayed in the demo's
precompute, every adopter would have had to invent their own matching.

## Also landed, also not a contract: field visibility

`backend/app/engine/visibility_engine.py` resolves the three-tier `public`/`protected`/`private`
field model against a viewer tier of `anonymous`/`authenticated`/`owner`, configured by
`discovery.result_visibility`. It is wired into `discovery/service.py` and `discovery/matching.py`,
so discovery cannot return a field the viewer's tier does not allow.

**It does not cover disclosure-on-consent.** Its axis is authentication; "sealed until mutual opt-in"
is a per-deal state question, and no engine path gates on it yet. Verticals built on confidential
matching still carry that gate themselves. See `../process/promotion-ledger.md`.

## See also

- [`README.md`](README.md) — the triangle and the three contracts
- [`commoncontext-to-clientsynth.md`](commoncontext-to-clientsynth.md) — the one edge still open
- This document supersedes, on fact, an earlier ecosystem survey dated 2026-07-21.
- `../process/promotion-ledger.md` — the scoring row this closes
