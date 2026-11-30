<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# Developer notice: what the engines need before wiki knowledge reaches a participant

**Date:** 2026-11-30. **For:** whoever is working on CommonContext, ClientSynth and Cosolvent.
**Please look first at:** section 1.

The 2026-11-24 changes built the generation contract, the page labels and hybrid retrieval. This notice
is about connecting them, and about one gap found while checking.

Statements about code were read from each engine's `main` on 2026-11-30: CommonContext `81826cb`,
ClientSynth `38d0d54`, Cosolvent `b5d1c79`. Nothing was run except the label derivation in section 3.2.

---

## 1. Most participant paths skip the safety filter (Cosolvent, roadmap S0-13)

`PARTICIPANT_SAFE_FILTERS` (`backend/app/modules/knowledge/service.py`) is applied in `ask()` only.
`search_reference_library` applies no filter of its own.

| Path | Code | Filtered | What happens to retrieved text |
|---|---|---|---|
| Public question and answer | `knowledge/router.py` `/ask` → `ask()` | Yes | |
| AI chat, where RAG query is enabled | `ai/router.py` `/query` → `query()` | No, and not by vertical either | Goes into the model's context |
| Reference question and answer | `ai/router.py` `/knowledge` → `knowledge_query()` | Only the caller's own filters | Goes into the model's context |
| Match story, past the first disclosure level | `deals/service.py` `_retrieve_domain_context` → `compose_narrative` | No | First 600 characters go in as written, under "Why this holds up (market context)", before the optional model rewrite |
| Deal Brief | the same → `render_brief_markdown` | No | Goes in whole, under "Value Drivers (from the reference library)" |

So any chunk labelled `demo_invented` or `generation` that is in a library can reach a participant,
including as market context in a deal document. Whether any running deployment holds such chunks has
not been checked.

**Suggested fix:** apply the filter inside `search_reference_library` by default, make curator tools
opt out explicitly, and add a test for each path above. You know the callers better; another way of
closing it is fine.

S0-13 is a Stage 0 exit condition.

---

## 2. Roadmap S0-3 has been restated (ClientSynth)

S0-3 is no longer the flattening adapter. It stays open as a Stage 0 exit condition, and all of it is
now ClientSynth work. Done means:

1. **A generation run takes a generation contract and applies it, showing its warnings.** Today
   `loadGenerationContract` and `applyContract` are called only from tests.
2. **Merged options are written to `constraints.options`, with a round-trip test that goes into the
   generator.** Today `applyContract` reads and writes `field.options`, while `jsonSchemaForField`
   (`lib/ai-generator.ts`) and `lib/validation/output-validator.ts` read `field.constraints.options`.
   The round-trip test checks `options`, so it passes.
3. **The field list comes from Cosolvent's profile-schema descriptor** (`export-profile-schema`).
   `buildAlignedSchemaDefinition` (`lib/population/schema-alignment.ts`) already converts it; only
   `scripts/e2e-generate-aligned.ts` calls it.

Items 2 and 3 meet badly as the code stands: converted fields keep their allowed values in
`constraints.options`, so a contract merged into them would neither narrow those values nor change
what the generator sees.

It follows from item 3 that a marketplace is configured before its population is generated.

Also open, outside S0-3: `examplesFor` has no caller, and a population does not record which contract
it came from.

---

## 3. Getting a wiki into the reference library with the right labels

### 3.1 A wiki in another repository cannot be fed in (CommonContext)

`build_from_inputs.py` reads wiki pages only from CommonContext's own `wiki/`. Needed: an option to
embed the pages of a pinned wiki export as they are, without ingesting them again.

### 3.2 The labels are lost on the way (CommonContext)

Wikis built with the wiki engine plugin use their own `evidence_class` values and a `story` type.
CommonContext ignores a value outside its own list and derives one. Run on 2026-11-30 against the
manufacturing wiki: all 17 story pages derive `evidence_class: interpretive` and `purpose: reference`,
the six imagined ones included. `reality`, the field that says whether a story happened, is not carried
onto chunks.

**Decided by the owner:**

- The two lists stay separate. A mapping is applied when pages are embedded.
- `reality` is carried onto each chunk. Cosolvent's loader already keeps extra metadata keys.
- A `story` page whose `reality` is anything other than `real` maps to `demo_invented`. That covers
  `composite`, `imagined` and `speculative`, and treats a missing or new value as invented. It does
  not apply to pages of other types, which have no `reality`.

**Not decided:** how the plugin's other grades map for real material. Please propose a mapping.

### 3.3 Showing invented stories (Cosolvent, after 1 and 3.2)

In question answering, an invented story is shown as a labelled illustration and is never evidence for
a claim. It stays out of match stories and Deal Briefs. Other `demo_invented` and `generation` material
stays excluded.

This changes part of the 2026-11-24 design, which leaves demo-invented material out altogether. If you
see a problem with it, please say so before building.

---

## 4. One new check

The owner has decided that a check should fail when the domain schema's `allowed_values` (which reach
`marketplace.yaml`) differ from the wiki's vocabulary pages (which reach the generation contract).
Neither list is generated from the other. Where the check lives is open. One candidate is beside
`wiki_compile.py` in CommonContext, which already has `--check`. Please say where you would put it.

---

## 5. Order

1. Section 1, the filter (S0-13).
2. Section 2, S0-3. It does not depend on section 3.
3. Section 3.2 before, or together with, 3.1, so that an outside wiki never arrives with its imagined
   stories labelled as ordinary reference.
4. Section 3.3.
5. Section 4, whenever it fits.

---

## For information

The pages that guide population generation (`vocabulary`, `rule`, `exemplar`, `axis`) will live in each
twin's own market wiki. Adding the four types to the wiki plugin is the owner's side. No change is
needed in the compiler: `wiki_compile.py --wiki <folder>` already reads such a folder and skips other
page types.

## Where the detail is

- [CommonContext → ClientSynth contract](../framework/integration-contracts/commoncontext-to-clientsynth.md), "To make it actionable"
- [Implementation status](../framework/integration-contracts/IMPLEMENTATION-STATUS.md)
- [Common metadata guide](../framework/manuals/common-metadata-guide.md), §3.4 and §7
- Items marked S0-3 and S0-13 are on the programme roadmap, which is not published
- [Story form](../framework/manuals/story-form.md), the rules for invented stories

Questions go to the owner.
