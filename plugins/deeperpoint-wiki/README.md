<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# The DeeperPoint wiki engine

The **one** shared engine for every DeeperPoint LLM-maintained wiki, packaged as a Claude Code
plugin. It replaces the byte-identical `scripts/validate_wiki.py` copies and the ingest, lint and
query commands that had accumulated in five wiki repos. A wiki carries only its `wiki.config.yaml`.

> **The rule (owner, 2026-09-20):** what generalizes lives here, where everyone can share it. What
> is genuinely specific to one wiki stays in that wiki under a distinctive name. The test, from
> this repository's design process (`framework/process/design-process.md`): can the next wiki get the behaviour by changing
> config rather than editing the skill? If yes it belongs here.

## Layout

```
.claude-plugin/marketplace.json            the marketplace; one plugin
plugins/deeperpoint-wiki/
  .claude-plugin/plugin.json
  scripts/validate_wiki.py                 the validator; --root <wiki> (default: nearest wiki.config.yaml at or above cwd, bounded by the git toplevel — so a vault nested in a twin resolves when you cd into it)
  skills/charter/                          /deeperpoint-wiki:charter  (draft) — with charter-template.md, question-bank.md
  skills/scan/                             /deeperpoint-wiki:scan     (draft) — with scan-brief.md, check-brief.md
  skills/ingest/SKILL.md                   /deeperpoint-wiki:ingest
  skills/lint/SKILL.md                     /deeperpoint-wiki:lint
  skills/query/SKILL.md                    /deeperpoint-wiki:query
```

## The skills, in the order a wiki uses them

1. **`charter`** (recipe stage 0) — interviews the sponsor, writes the wiki's charter and a log of
   the sponsor's rulings in their own words. **Draft, work in progress:** used on one wiki so far,
   and it will change as other wikis use it.
2. **`scan`** (recipe stage 4) — one research scan per topic into an intake note, and a second
   agent that re-fetches every source and checks every quotation word for word. **Draft, work in
   progress:** run on one wiki so far.
3. **`ingest`** — one item, or the approved plan of an intake note, into the wiki.
4. **`lint`** — the validator, then a semantic audit of a random batch of pages.
5. **`query`** — answers a question from the wiki, with citations.

The [build recipe](../../framework/manuals/wiki-to-twin-recipe.md) says when each is used.

## Install

Once per person:

```
/plugin marketplace add DeeperPoint/MarketForge
/plugin install deeperpoint-wiki@marketforge
```

Or once per wiki, in that wiki's project `.claude/settings.json`, so anyone who trusts the folder
gets the plugin:

```json
{
  "extraKnownMarketplaces": {
    "marketforge": { "source": { "source": "github", "repo": "DeeperPoint/MarketForge" } }
  },
  "enabledPlugins": ["deeperpoint-wiki@marketforge"]
}
```

CI that needs the validator without Claude present checks this repo out at a release tag and runs
`python plugins/deeperpoint-wiki/scripts/validate_wiki.py --root <wiki>`.

## The config contract — `wiki.config.yaml`

The validator reads `wiki` and `types`. The skills read everything. Every key outside `wiki` and
`types` is optional, and **every default equals the behaviour the config-driven ingest skill had
before this repo existed**, so a wiki that ran on it needs no config change.

```yaml
wiki:
  name: <display name>            # announced before any write
  root: wiki                      # the vault directory
  link_roots: []                  # optional: extra pages/ directories (relative to the root) whose slugs count as
                                  # link targets but are not validated — a layered vault names its upstream here

authority:                        # contradiction rule
  primacy_document: null          # a page slug, or null = no canon: record disagreements, never adjudicate
  primacy_note: null

classification:                   # prose per page type; the ingest skill classifies against it
  source: "..."
  story: "..."

types:                            # page type -> folder, with optional per-type frontmatter rules
  concept: { subdir: concepts }
  story:
    subdir: stories
    required_fields: [story_type, evidence_class]
    field_enums: { story_type: [...], evidence_class: [...] }

ingest:                           # editorial policy; defaults shown
  frontmatter:                    # field names the skill writes, per type
    source: [title, type, url, published_date, source, summary]
    story:  [title, type, url, published_date, source, summary]
  body_sections:                  # H2 sections per type
    story:  ["Summary", "Why it matters", "Links"]
    source: ["Summary", "Why it matters", "Links"]
  entity_creation: free           # free | plan-only
  concept_creation: curated       # curated (only when a synthesis theme emerges) | free
  dedup: canonical_url            # canonical_url | off
  commit: current                 # current | branch   (branch name: wiki-ingest-<slug>)
  staging: null                   # a folder of research digests awaiting a decision, e.g. intake
  transcript_helper: scripts/get_transcript.py   # optional; the skill stops if a media URL needs it and it is absent
  contradictions: record          # record (state the disagreement, no status change) | mark ("### Contradiction" block + status: contradicted + log line)
  rules: []                       # house rules, prose; the skill follows them when planning and writing (page structure, citation form, what never to paste)

vocabulary:                       # optional hook; absent = no vocabulary capture step
  registry: <path>                # the wiki-owned controlled-vocabulary file the skill may append to
  protocol: <page slug or path>   # the rules of capture; read before proposing any term
  declaration_keys: []            # frontmatter list keys a page may declare (fed to the wiki's exporter)
  validate: <shell command>       # optional parse check run after an append

lint:
  prompt: null                    # a prompt file; null = the skill's built-in checklist
  batch: { min: 5, max: 8, from: [concepts, entities] }
  commit: branch                  # branch name: wiki-lint-audit

query:
  save_type: concept              # the page type a saved synthesis becomes
  commit: branch                  # branch name: wiki-query-<slug>
```

## Migrating a wiki onto the engine

1. Write `wiki.config.yaml` (copy a sibling's and change the values).
2. Delete `scripts/validate_wiki.py` and any `.claude/commands/wiki-*.md`, `.claude/skills/wiki-*`
   or `.agents/workflows/wiki-*.md` the repo carries.
3. Add the project `.claude/settings.json` above.
4. Run `/deeperpoint-wiki:lint`; the validator must pass before the first ingest.

Anything a wiki does that this config cannot express keeps its own command under a distinctive
name in that wiki until a second wiki reaches for it.

## Origin

Consolidated 2026-09-20 from the ingest, lint and query commands and the identical validator copies
that had accumulated in five separate wiki repositories. One wiki's vocabulary-capture step is the
model for the `vocabulary` hook.

## Licence

MIT. See `LICENSE` at the root of this repository.
