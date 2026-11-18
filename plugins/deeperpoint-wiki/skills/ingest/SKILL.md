---
name: ingest
description: Ingest a document, article, paper, podcast, video, or staged research digest into the DeeperPoint wiki in the CURRENT repo — classify it by the wiki's own rules, cross-link entities and concepts, capture controlled-vocabulary terms under the wiki's protocol, update the index and log, validate and commit. Use when the user wants to add, ingest, capture or promote a link, file or digest into a wiki. Reads wiki.config.yaml; nothing wiki-specific is hard-coded here.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# ingest — one item into the wiki you are standing in

Load one external item, classify it, cross-reference the wiki, propose a plan for **the user's
approval**, then write pages, validate and commit. Everything specific to the wiki — page types,
folders, classification rules, authority stance, frontmatter names, body shape, commit mode,
staging and vocabulary capture — comes from `wiki.config.yaml`. **Do not hard-code any of it.**

**Input:** `$ARGUMENTS` — a URL, a local file path, pasted text, or a digest in the wiki's staging
folder. Add `as <type>` to force the page type.

---

## Step 0 — Resolve and announce the target wiki (every time, first)

1. Resolve `<root>`: starting from the current directory, walk **upward** to the nearest
   directory that contains `wiki.config.yaml`, stopping at `git rev-parse --show-toplevel`.
   For a stand-alone wiki that is the repo root; for a vault nested inside another repo (a
   twin's `knowledge/local/`, or a generated merged view) it is the vault directory — so `cd`
   into the vault to target it. Every path below is relative to `<root>`. Never read or write
   another repo's files.
2. **If no `wiki.config.yaml` is found on that walk, STOP:** you are not inside a wiki, and there
   is no fallback to any other repo's or vault's config.
3. Announce, and proceed only if it is the wiki the user meant:

   > Target wiki: **<wiki.name>**  (root: `<root>`)

4. Load the config. The defaults below apply wherever a key is absent — they are the behaviour the
   engine had before it was shared, so an existing wiki needs no change:

   | Key | Default |
   |---|---|
   | `wiki.root` | `wiki` |
   | `authority.primacy_document` | `null` — no canon; record disagreements, never adjudicate |
   | `classification.<type>` | source / story prose only |
   | `ingest.frontmatter.<type>` | `[title, type, url, published_date, source, summary]` |
   | `ingest.body_sections.<type>` | `["Summary", "Why it matters", "Links"]` |
   | `ingest.entity_creation` | `free` |
   | `ingest.concept_creation` | `curated` |
   | `ingest.dedup` | `canonical_url` |
   | `ingest.commit` | `current` |
   | `ingest.staging` | `null` |
   | `ingest.transcript_helper` | `scripts/get_transcript.py` |
   | `ingest.contradictions` | `record` |
   | `ingest.rules` | `[]` — no house rules beyond this skill |
   | `vocabulary` | absent — no capture step |

---

## Step 1 — Acquire the content

Capture, where available, **title, canonical URL, author or publication, and publication date.**

- **Article, blog, news, paper URL** → `WebFetch` for clean Markdown.
- **YouTube, podcast, audio** → run `ingest.transcript_helper` if it exists; otherwise stop and say
  the helper is not installed.
- **Local file** → read it. **Pasted text** → use it; ask for URL and date if missing.
- **A digest in `ingest.staging`** (for example `intake/2026-09-07-*.md`) → the digest is not a
  source. Read its *proposed ingest plan*; each proposed item is a separate candidate with its own
  original document, which is what the new page cites. On completion append a dated **Decision**
  block to the digest (promoted / declined / split, naming pages made) and log it.

If content cannot be loaded, stop and report. **Never fabricate a body.**

---

## Step 2 — Dedup (`ingest.dedup`)

Search `<root>/<wiki.root>/pages/` for the canonical URL. If a page already cites it, **stop** and
offer to *update* that page. Near-duplicates (the same development from another outlet) link to the
existing page rather than creating one.

---

## Step 3 — Classify

Decide the page type against `classification` prose in the config — any type with an entry is a
candidate, not only source and story. A hint in `$ARGUMENTS` (`as story`, `as reference`) wins.
When in doubt: if the item's value is *illustrative* it is a story; if *definitional* it is a source.

---

## Step 4 — Plan (THE APPROVAL GATE)

Present a concise plan headed `Ingesting into: <wiki.name>` and **wait for approval before
writing anything.** Apply every prose rule in `ingest.rules` while planning and writing; they are
the wiki's house style and outrank this skill's defaults where the two differ. The plan lists:

1. **The new page** — slug (`lower_snake_case`), path `<root>/<wiki.root>/pages/<types[type].subdir>/<slug>.md`,
   and its frontmatter using exactly the field names in `ingest.frontmatter[type]`, plus every
   `required_fields` and `field_enums` value the config declares for that type (an `evidence_class`,
   a `story_type`, a `markets` tag, route-record fields — whatever the config names).
2. **Entity pages** to create or update — per `ingest.entity_creation`: `free` creates them as the
   item warrants; `plan-only` lists them for the user to choose.
3. **Concept pages** — per `ingest.concept_creation`: `curated` means link to *existing* concept
   pages and propose creating or updating one only when a genuine synthesis theme emerges, saying
   so explicitly; concept pages are few, the story stream is where volume lives.
4. **Vocabulary capture** — only if `vocabulary` is configured. Read `vocabulary.protocol` first.
   List each proposed term with the status the protocol allows the tool to write. **Never invent,
   guess, transliterate or machine-translate a term**; a term without the provenance the protocol
   demands enters as the protocol's "needs provenance" state or not at all. If the item names none,
   say so.
5. **Index and log** entries, each with a one-line semantic summary (Step 5).

---

## Step 5 — Execute (once approved)

1. **Write the page** with dated frontmatter and the H2 sections in `ingest.body_sections[type]`.
   Summarize and quote sparingly; **never paste raw article, transcript or licensed standard text**
   — cite a paywalled standard and ingest the body's public explanation of it.
2. **Update entity pages** with line-anchored inline citations, e.g.
   `[[<subdir>/<slug>#L12-L18|<Publication> — <headline>]]`.
3. **Cross-link concept pages**; create or update one only if the approved plan said so.
4. **Contradictions** (`ingest.contradictions`). If the item contradicts an existing page:
   `record` states the disagreement plainly on the page and in the log, adjudicating nothing;
   `mark` adds a `### Contradiction: <A> vs <B>` block linking both sources, sets
   `status: contradicted` on the page, and notes it in the log for the curator. A wiki with an
   `authority.primacy_document` says which claim stands; one without leaves both standing.
5. **Declared vocabulary.** If `vocabulary.declaration_keys` names frontmatter list keys (for
   example `designations`, `process_operations`, `aliases`), populate them on the pages that
   carry canonical tokens, so the wiki's exporter picks them up.
6. **Vocabulary registry.** For approved terms, append to `vocabulary.registry` exactly as the
   protocol's schema says, then run `vocabulary.validate` if set. The registry is not a page; the
   validator does not check it, so the parse check is the only guard.
7. **Update `<wiki.root>/index.md`** under the section for the page's type, and **append one line to
   `<wiki.root>/log.md`**: date, kind, source, what was added or changed.

**Semantic Summary Rule.** Every index entry says what the page *knows*, never where it came from;
the LLM router reads only the index to decide what to open.

- ✅ `[[entities/deepseek_r1|DeepSeek R1]] — MoE reasoning model, ~$0.017/run warm on OpenRouter; near-frontier reasoning at a fraction of frontier cost.`
- ❌ `[[entities/deepseek_r1|DeepSeek R1]] — page about the DeepSeek R1 model.`

---

## Step 6 — Validate

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_wiki.py" --root "<root>"   # <root> = the REPO root from Step 0 (git toplevel), never the wiki/ vault folder
```

Fix slug, frontmatter, enum and broken-link errors and re-run until clean. If the wiki still
carries its own `scripts/validate_wiki.py`, use the plugin's and tell the user the copy can go.

---

## Step 7 — Commit (`ingest.commit`)

- `current`: `git add <wiki.root>/` (plus the staging digest and registry if touched), commit
  `WIKI: ingest <title>` on the current branch. **Do not push.**
- `branch`: `git checkout -b wiki-ingest-<slug>` first, then the same commit; show `git status`
  and leave the merge to the user.

Show `git status` and stop.
