---
title: 'CommonContext -> ClientSynth — Integration Contract'
status: canonical
category: integration-contracts
owner: Mustafa Uzumeri
updated: '2026-11-30'
summary: 'Contract for CommonContext compiling wiki pages (vocabulary, rules, example values, persona axes) into the generation contract ClientSynth reads. Both halves built; not yet connected in a run.'
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# CommonContext → ClientSynth — Integration Contract

> **Status:** Designed ✅ | Built 🟡 **Both halves are built and tested against each other. Nothing
> connects them in a run, so no population uses a contract yet.** Verified 2026-11-29 against
> CommonContext `81826cb` and ClientSynth `38d0d54` (main).
> **Priority:** Critical. Of the edges between the three engines, this is still the only one by which wiki
> knowledge does not reach the engine that needs it. It is narrower than before: the vocabulary file
> and adapter of the earlier design (roadmap S0-3) were never built, and a contract that both sides
> read has replaced them. What it needs before it can be used is in
> [To make it actionable](#to-make-it-actionable). The evidence is in
> [`IMPLEMENTATION-STATUS.md`](IMPLEMENTATION-STATUS.md).

---

## What this contract enables

Without it, ClientSynth generates synthetic participants from generic placeholder values ("Grain
Exporter A", "Grade: Medium"). With it, the values a participant may carry, the rules that tie one
field to another, realistic example values and the market's real dimensions of variation all come
from pages in the wiki. A curator reviews those pages like any other.

The developer's reason for the design, from the commit that built it: the generator's permitted
values, rules and examples "lived in code and in a hand-populated example_data table, while the
knowledge they encode lived in the wiki. The two drifted silently, and the drift surfaced as a
synthetic population contradicting the reference library the same system answers questions from."
One curated source now feeds both.

## What changed on 2026-11-24

The earlier version of this contract specified a vocabulary file, `<vertical>_vocab.yaml`. It was to
be derived from the domain schema's `allowed_values`, committed beside the schema, and read by
ClientSynth before generation, with an adapter mapping `allowed_values` to ClientSynth's
`constraints.options` (roadmap S0-3; the roadmap is not part of the public repository). None of that was built.

Instead, four commits built a different path:

| Repository | Commit | What it added |
|---|---|---|
| CommonContext | `b884691` | A frontmatter contract for wiki pages, with four labels that travel onto every chunk |
| CommonContext | `2e5eb26` | `wiki_compile.py`, which compiles four page types into `generation_contract.json` |
| ClientSynth | `faa072a` | The two rule types that had been declared and never applied, `conditional_enum` and `range_constraint` |
| ClientSynth | `d1b5162` | `lib/commoncontext/generation-contract.ts`, which loads a contract and merges it into a schema |

The domain schema's `allowed_values` still feed Cosolvent's `marketplace.yaml` through `configgen`.
They do not reach ClientSynth by any built path.

---

## Interface

### The source: four page types in the wiki

One page per thing, so each can be reviewed, cited, superseded and linked. The compiler reads the
page's frontmatter and ignores its body.

| `type:` | One page per | Required frontmatter | Compiles to |
|---|---|---|---|
| `vocabulary` | Controlled term | `field` (the participant field it constrains); `preferred_label` (or `title`). Optional: `alternative_labels`, `broader`, `narrower` | `permitted_values[field]`, `vocabulary[field]`, and the alternative labels as `synonyms` |
| `rule` | Domain constraint | `rule:` with `type` (one of the four below), `source_field`, `target_fields`, a non-empty `config`, and `severity` (`error`, the default, or `warning`). Optional: `id` (default: the file name) | `seed_rules`, in ClientSynth's `SeedRule` shape, camelCase included |
| `exemplar` | Field with realistic values | `field`; a non-empty `examples` list, each item a `value` with an optional `source` | `examples[field]` |
| `axis` | Dimension of real variation | `axis` (or `title`); `values`. Optional: `field` | `persona_axes` |

The four rule types are `dependency`, `exclusion`, `conditional_enum` and `range_constraint`. A
rule of any other type fails the compile. A second rule with the same `id` fails it too.

Pages of these types are generator seed material. CommonContext derives `purpose: generation` and
`evidence_class: demo_invented` for them unless a page declares otherwise, and a page that declares
`purpose: reference` fails the compile. The labels are defined in CommonContext
`schemas/wiki_page_frontmatter.schema.json`.

Two pages, written from the test fixture the two repositories share:

```yaml
---
title: 3-axis milling
type: vocabulary
field: processes
preferred_label: 3-axis milling
alternative_labels: [3 axis mill, vertical milling]
broader: [milling]
---
```

```yaml
---
id: certs_by_headcount
title: Certifications follow headcount
type: rule
summary: Only shops above 500 people hold the full aerospace stack.
rule:
  type: conditional_enum
  source_field: headcount
  target_fields: [certifications]
  config:
    conditions:
      - when: {gt: 500}
        allow: [AS9100D, NADCAP, ISO 9001:2015]
      - when: {gt: 0}
        allow: [ISO 9001:2015]
---
```

### The command

```bash
cd CommonContext
.venv/bin/python wiki_compile.py --wiki <folder of wiki pages> --vertical <slug> \
    -o outputs/generation_contract.json
.venv/bin/python wiki_compile.py --wiki <folder> --vertical <slug> --check   # report only, write nothing
```

`--wiki` defaults to CommonContext's own `wiki/` and `--vertical` to `grain`. The compiler reads
every Markdown page under the folder it is given, so it can read a wiki kept in another repository.
Every page that fails is reported, the run exits non-zero, and nothing is written.

### The output: `generation_contract.json`

```json
{
  "contract_version": "1.0",
  "vertical": "<slug>",
  "compiled_at": "<YYYY-MM-DD>",
  "supported_rule_types": ["dependency", "exclusion", "conditional_enum", "range_constraint"],
  "permitted_values": { "<field>": ["<preferred label>", "..."] },
  "vocabulary": { "<field>": [{ "preferred_label": "", "alternative_labels": [], "broader": [], "narrower": [], "source_page": "" }] },
  "synonyms": { "<preferred label>": ["<alternative label>", "..."] },
  "seed_rules": [{ "id": "", "name": "", "type": "", "sourceField": "", "targetFields": [], "config": {}, "description": "", "severity": "error", "source_page": "" }],
  "examples": { "<field>": [{ "value": "", "source": "" }] },
  "persona_axes": [{ "axis": "", "values": [], "field": "", "source_page": "" }]
}
```

The literal compiler output both repositories test against is
`ClientSynth/__tests__/fixtures/generation-contract.json`.

### How ClientSynth uses it

In `lib/commoncontext/generation-contract.ts`:

- **`loadGenerationContract(raw)`** checks every rule against the types this build implements
  (`IMPLEMENTED_RULE_TYPES`) and rejects unknown ones by name. One unknown rule does not cost the
  other rules, and one malformed rule does not cost the vocabulary. So the gate runs both ways: the
  compiler refuses to emit a type the generator lacks, and the generator refuses to accept one.
- **`applyContract(definition, contract)`** merges a contract into a schema definition without
  weakening it:
  - a field's options are intersected with the contract's permitted values, not replaced by them;
  - an empty intersection keeps the schema's options and warns;
  - a rule whose id is already defined locally keeps the local version and warns;
  - a field the contract does not mention is left alone.
- **`examplesFor`**, **`permittedValuesFor`** and **`expandSynonyms`** read single values out of
  the contract.

All four rule types are enforced end to end since `faa072a`: the validator checks them, the
generator's prompt states them, and the job retries a record that breaks an error-severity rule.
Free-text fields with no vocabulary page (a business name, notes) are still written by the model.

The population diversity checks (`lib/validation/diversity-metrics.ts`) report a persona axis that
the contract declares and the population never produces. Their tests run in CI.

---

## To make it actionable

What has to be built or decided before a wiki's pages shape a population. The first three are in
ClientSynth and are small. The fourth and fifth each needed a decision first; both were ruled on
2026-11-30. Items 1, 2 and 4 are what remains of roadmap S0-3.

1. **Connect the contract to a run.** ClientSynth calls `loadGenerationContract` and
   `applyContract` only from its tests. No API route, job option or file location accepts a
   contract, so generation never uses one. Needed: a way to give a job its contract (an upload
   with the schema or the job, or a path), applied before generation, with the warnings shown to
   whoever runs it. *ClientSynth.*
2. **Write the options where the generator reads them.** `applyContract` reads and writes a field's
   `options`. The generator (`lib/ai-generator.ts`, `jsonSchemaForField`) and the output validator
   read `constraints.options`, which is where an imported schema keeps them. As written, merged
   vocabulary would not become the JSON-schema `enum` that keeps values in the vocabulary. The
   intersection would also not see the options a schema already holds. The round-trip test checks
   `options`, so it passes. Needed: one shape on both sides, and a round-trip test that goes on
   through `jsonSchemaForField`. *ClientSynth.*
3. **Feed the examples to the generator.** The generator's example path still reads only the
   `example_data` table. `examplesFor` exists, but nothing calls it. *ClientSynth.*
4. **Get the schema's fields in.** The contract keys everything by field name, so the schema
   ClientSynth generates against must use the field names the wiki pages name. ClientSynth's import
   route (`app/api/v1/schemas/import/route.ts`) still takes a flat `schema_definition.fields` list.
   It passes `constraints` through untouched. CommonContext's domain schema is still nested by
   entity, and nothing flattens it: this half of S0-3 is still open.

   **Ruled 2026-11-30:** the field list comes from the profile-schema descriptor Cosolvent publishes
   (`python -m cli export-profile-schema <type>`), which carries the marketplace's own field names,
   types and options. CommonContext does not export a flat list. ClientSynth already accepts the
   descriptor at export time, and has a converter that turns it into generation fields with
   `constraints.options` (`lib/population/schema-alignment.ts`, `buildAlignedSchemaDefinition`),
   which only `scripts/e2e-generate-aligned.ts` calls (`38d0d54`). Needed: take the descriptor when a
   job is set up, and merge the contract into the converted fields (items 1 and 2). It follows that
   the marketplace is configured before its population is generated. *ClientSynth.*
5. **Write the pages.** No wiki in use has a page of the four types. The manufacturing wiki (137
   pages on 2026-11-29) and the workplace cultures wiki have none. The wiki engine plugin does not
   define the types either, so a wiki's `wiki.config.yaml` has nowhere to declare them. Needed:
   - the four types added to the plugin's page types, with their required fields;
   - a curator who writes them.

   **Ruled 2026-11-30:** the pages live in the market wiki inside the twin (place 3 of the
   [knowledge organization manual](../manuals/knowledge-organization-manual.md)), because they are
   keyed to one market's profile fields. Definitions of the terms stay in the general wiki and are
   cited. Two markets that share a field each keep their own page. `wiki_compile.py --wiki` can
   already read that folder.

   *Plugin; then the market's curator.*
6. **Record which contract a population came from.** The contract carries `contract_version` and
   `compiled_at`. Nothing copies them onto the population, so a population generated before a
   vocabulary change cannot be told apart from one generated after it. *ClientSynth.*
7. **Keep the two lists of rule types in step.** CommonContext's `SUPPORTED_RULE_TYPES` and
   ClientSynth's `IMPLEMENTED_RULE_TYPES` are kept in step by hand, and both list the same four
   today. Because each side rejects what the other does not support, a mismatch fails loudly. But it
   fails at compile or load time, not before. *Low priority.*

The capacity-exchange twin, which already pins the manufacturing wiki (recipe stage 7), is the
natural place to try items 1 to 5. The
[recipe's stage 8](../manuals/wiki-to-twin-recipe.md#stage-8--hand-to-the-twin), the hand-off to the
twin, is not written, and this contract is half of what it needs.

---

## Open questions

1. **What is the minimum vocabulary to produce believable profiles?** The earlier hypothesis was
   five to eight constrained fields per participant type. It is still untested on any vertical.
2. **How are uneven distributions specified?** Some fields should not be uniform (most exporters
   might ship through one corridor). The earlier proposal of a `distribution` key was not built:
   axis pages list values without weights. ClientSynth has its own per-field `distributionConfig`
   (`lib/types/schema-extensions.ts`). Whether weights belong on axis pages, or stay in
   ClientSynth's schema, is open.
3. **Does the generation contract close roadmap S0-3?** *Answered 2026-11-30: no.* S0-3 stays
   open, restated as items 1, 2 and 4: connect the contract to a run, write the options where the
   generator reads them, and take the field list from Cosolvent's descriptor. All three are
   ClientSynth work.
