---
title: 'Integration Contracts — Implementation Status'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-11-30'
summary: What each integration contract actually has built, verified by direct survey of the engine repos.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Integration Contracts — Implementation Status

> **Method:** a direct survey of the main branch of each engine on **2026-11-29**: Cosolvent
> `b5d1c79`, ClientSynth `38d0d54`, CommonContext `81826cb`. The previous survey was 2026-09-02.
> This document records what is **built**, with the file or commit that proves it.
>
> **The contracts say what the interface *is*. This says what exists.** When they disagree, this
> file is closer to the code and wins on fact; the contract wins on intent.

## Summary

| Contract | Built | One line |
|---|---|---|
| **CommonContext → Cosolvent** (domain schema → `marketplace.yaml`) | 🟢 **Yes** | `configgen`, validated against the real `MarketplaceConfig`; also run by `provision-twin --domain-schema` |
| **CommonContext → Cosolvent** (reference library → `reference_library`) | 🟢 **Yes**, for documents and CommonContext's own wiki | `load-references`, an upsert since 2026-11-24. Chunks carry four labels. Only the public `/ask` route leaves out demo-invented and generation-only chunks; AI chat, match stories and deal briefs do not. A wiki in another repository cannot be fed in yet |
| **ClientSynth → Cosolvent** (population export → ingest) | 🟢 **Yes** | `load-population`, `stamp-population`, `verify-population` and HTTP routes; a signature or a keyless content-hash watermark, admitted by policy |
| **Cosolvent → ClientSynth** (profile schema → export check; no contract document yet) | 🟢 **Yes**, at export | `export-profile-schema`; ClientSynth's export page takes the descriptor and validates records against it before shipping |
| **CommonContext → ClientSynth** (generation contract → generation) | 🟡 **Both halves; not connected** | `wiki_compile.py` emits it and `generation-contract.ts` loads and merges it, round-trip tested. No run uses it; see the contract for the seven items still to do |

---

## CommonContext → Cosolvent — 🟢 built

**Domain schema → `marketplace.yaml`.** `Cosolvent/backend/configgen/`, whose README states the
guarantee that makes it trustworthy:

> It **imports Cosolvent's `app.core.marketplace_config.MarketplaceConfig`** and uses it as an
> acceptance oracle: it never emits a config that doesn't deserialize and pass `cross_validate`.
> So "valid" is not approximated — it's the actual runtime contract.

Exercised on a second vertical: `backend/configgen/tests/test_grain.py`, against
`CommonContext/schemas/grain_trade_schema.yaml`. Run as the CLI subcommand `generate-config`, or as
the `configure` stage of `provision-twin` with `--domain-schema`.

**Reference library → `reference_library`.** CommonContext's `build_from_inputs.py` converts
everything in `inputs/`, embeds the documents and the pages of CommonContext's own `wiki/`, and
writes one export, `generated_refs.jsonl`, with each chunk marked `source_layer: raw` or `wiki`
(`export_references.py` and `seed_reference_library.py` are the step-by-step equivalents). Cosolvent
loads it with `python -m cli load-references <file>`, or the `knowledge` stage of `provision-twin`.
Changes of 2026-11-24, all from one review of the knowledge architecture:

| Change | Where | Commit |
|---|---|---|
| Every chunk from a wiki page carries the page's four labels: who owns it, how far it was reviewed, what kind of evidence it is, and whether it may be cited to a participant | CommonContext `schemas/wiki_page_frontmatter.schema.json`, `chunk_and_embed.py` | `b884691` |
| Tagging and embedding are cached on the chunk's text, so re-ingesting one edited page pays for its changed chunks only | CommonContext `chunk_cache.py` | `bc778bc` |
| Loading is an upsert: unchanged chunks update in place, new text inserts, removed text is deleted | Cosolvent `app/modules/knowledge/service.py` | `dfe189d` |
| Retrieval ranks by meaning and by exact terms together (rank fusion), so a query for a standard's number finds that standard first | same | `e2acf37` |
| `ask()`, behind the public `/ask` route, leaves out chunks labelled demo-invented or generation-only by default (see the gap below) | same (`PARTICIPANT_SAFE_FILTERS`) | `e2acf37` |
| A golden set of eight queries measures retrieval in CI (hybrid: MRR 1.0; vector-only: 0.53) | Cosolvent `app/modules/knowledge/evaluation.py`, CI | `65741dc` |

**Gap, found 2026-11-30:** the exclusion is applied in `ask()` only. `search_reference_library`
applies none itself, and the AI module's `/query` and `/knowledge` routes, match story composition
and the Deal Brief call it directly (`app/modules/ai/service.py`, `app/modules/deals/service.py`,
`b5d1c79`). `/knowledge` passes only the caller's filters. Read from the code; not run. Roadmap
S0-13.

**Not built:** feeding a wiki kept in another repository. `build_from_inputs.py` reads wiki pages
only from CommonContext's own `wiki/`, where its own ingest step writes them, and has no option to
point elsewhere. A wiki built with the wiki engine plugin also labels its pages in its own words,
which CommonContext does not read (common metadata guide, §3.4).

This does not block assembly (recipe stage 9) for documents. It blocks a twin's reference library
being its wiki.

## ClientSynth → Cosolvent — 🟢 built

`Cosolvent/backend/cli/load_population.py` and `stamp_population.py`, plus HTTP ingest routes
(`feature/population-ingest-api`, merged 2026-08-16). The commits of that date test the seam rather
than each side alone:

- *"ingest a real ClientSynth population end to end"*
- *"assert byte-identical canonicalisation with ClientSynth"* — the cross-language conformance that
  makes the watermark verifiable rather than merely computed
- *"assert the HTTP routes enforce the same boundary"* — the file path and the HTTP path cannot drift

ClientSynth's side merged the same day: `feature/cosolvent-population-export`.

Since then (merged 2026-10-22, PR #41): a second, keyless watermark tier, a content hash beside the
signature (`5609d1e`). Records are admitted by a configured policy, `signature` or `hash`
(`86d53ea`), and `python -m cli verify-population` checks a file without a database (`4ac9841`).
`provision-twin` loads a population as its `population` stage.

This does not block assembly (recipe stage 9).

## Cosolvent → ClientSynth — 🟢 built, at export time

`Cosolvent/backend/cli/export_profile_schema.py` (2026-08-16) publishes one participant type's
profile schema as a JSON descriptor: field names, types, whether each is required, and the options
of select fields. *"Cosolvent owns the marketplace configuration, so it publishes the contract that
generators code against rather than having them parse `marketplace.yaml`."* ClientSynth's export
page (`app/dashboard/jobs/[id]/export/page.tsx`) takes the descriptor and validates records against
it before shipping, so a schema violation shows at export rather than as a rejection at ingest.
`provision-twin` writes the descriptors as its `contract` stage (`--schema-dir`).

It is used at export, not at generation: ClientSynth does not generate against it. It is the source ruled on
2026-11-30 for the field list the generation contract needs (the CommonContext → ClientSynth
contract, item 4).

## CommonContext → ClientSynth — 🟡 both halves built, not connected

**The earlier design is gone.** The 2026-09-02 survey found an adapter missing: one to flatten the
domain schema and map `allowed_values` to ClientSynth's `constraints.options` (roadmap S0-3). It was
never built. On 2026-11-24 a different path was built: wiki pages compile into a generation contract
that ClientSynth reads.

| Side | What exists | Commit |
|---|---|---|
| **CommonContext compiles** | `wiki_compile.py --wiki <folder> --vertical <slug>`: four page types (vocabulary, rule, exemplar, axis) into `generation_contract.json`. An unknown rule type fails the compile | `2e5eb26` |
| **ClientSynth loads and merges** | `lib/commoncontext/generation-contract.ts`: rejects rule types it does not implement, by name; intersects options rather than replacing them; keeps a locally defined rule over a compiled one; warns on both | `d1b5162` |
| **ClientSynth enforces all four rule types** | `dependency` and `exclusion`, as before; `conditional_enum` and `range_constraint`, declared since CS-102 and applied nowhere until now | `faa072a` |
| **They agree on the shape** | A round-trip test against the literal compiler output (`__tests__/generation-contract-roundtrip.test.ts`) | `d1b5162` |
| **The population is measured as a whole** | Diversity checks, including persona axes the contract declares and the population never produces; tests in CI | `485ea5b` |

**What is missing,** in short (the contract has the detail):

1. Nothing outside the tests calls the loader or the merge: no route, job option or file takes a
   contract.
2. The merge writes `options`; the generator and validator read `constraints.options`.
3. The generator's example path does not read the contract's examples.
4. The schema's field list still has no way in, and its field names must match the wiki pages'.
   Ruled 2026-11-30: it comes from Cosolvent's profile-schema descriptor (above). Roadmap S0-3
   stays open as items 1, 2 and 4.
5. No wiki has a page of the four types, and the wiki engine plugin does not define them.
6. A population does not record which contract it was generated from.
7. The two lists of rule types are kept in step by hand.

> ### Why this still matters
>
> The import route succeeds either way. An imported field arrives with `constraints: {}`, the
> generator has no `enum` to emit, and generation falls back to **exactly the generic placeholders
> this contract was written to prevent**. It fails silently and plausibly. Item 2 would make a
> connected contract fail the same way, and the round-trip test would not catch it, because it
> checks `options`.

---

## What this does not cover

**Scoring is not an integration contract, but it was the ecosystem's pivotal gap and it is closed.**
The ecosystem survey of 2026-07-21 recorded that Cosolvent could not host the weighted, slot and
gate scoring. That scoring lived only in the manufacturing twin's Mode-1 precompute script, which
blocked live matching for *every* vertical.

Built since: `Cosolvent/backend/app/core/marketplace_config.py` defines `MatchProfile` —
`vector_weight`, weighted `slots` (each with a comparator), `hard_gates`, and a validator enforcing
that the weights sum to 1.0 — consumed by `app/modules/discovery/matching.py` as a *"config-driven
weighted-slot + hard-gate model"*, which returns gate failures **flagged rather than dropped** so
that "why gated out" stays visible.

This is the mechanism/policy razor landing correctly: the engine holds the mechanism,
`marketplace.yaml` holds the weights. It is what makes "the engines are canonical, everything else is
the application owner's" a boundary that can actually hold — had scoring stayed in the demo's
precompute, every adopter would have had to invent their own matching.

## Also landed, also not a contract: field visibility and the sealed counterparty

`backend/app/engine/visibility_engine.py` resolves the three-tier `public`/`protected`/`private`
field model against the viewer, configured by `discovery.result_visibility`. It is wired into
discovery and profiles, so neither can return a field the viewer's tier does not allow.

**Disclosure on consent is now in the engine** (2026-09-05, `4102683`, `12116cb`; the 2026-09-02
survey said it was not). A fourth viewer tier, `sealed`, holds a deal counterparty to what an
anonymous viewer sees until the deal's disclosure level advances by mutual opt-in
(`app.modules.deals.service.is_sealed_from`). Discovery search, which has no deal context, does not
use it. Whether this closes roadmap S0-2 has not been checked against the roadmap's wording.

## Also landed: provisioning in one command

`python -m cli provision-twin` (`backend/cli/provision.py`, 2026-09-15) runs six stages in their
load-bearing order: preflight, configure, knowledge, contract, population, precompute. Each stage
calls the same function as its standalone command; `--skip`, `--only` and `--dry-run` select and
preview stages. `Cosolvent/docs/operations-runbook.md` (2026-10-20) is the operator's reference.

## See also

- [`README.md`](README.md) — the triangle and the three contracts
- [`commoncontext-to-clientsynth.md`](commoncontext-to-clientsynth.md) — the one edge still open
- [`../manuals/common-metadata-guide.md`](../manuals/common-metadata-guide.md) — what drifts across these seams, and how to see it
- This document supersedes, on fact, its own survey of 2026-09-02 and an earlier ecosystem survey dated 2026-07-21.
- `../process/promotion-ledger.md` — the scoring row this closes
