---
name: query
description: Answer a synthesis question from the DeeperPoint wiki in the CURRENT repo — route through index.md, read only the relevant pages, answer with inline wikilink citations, flag gaps and contradictions, and optionally file the answer back as a permanent page so the intelligence compounds. Use when the user asks the wiki a question, wants a comparison or summary across pages, or wants a synthesis saved. Reads wiki.config.yaml.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# query — synthesize from what the wiki already knows

Use `ingest` for *new external* material. Use this for questions answered by *combining existing
pages*: comparisons, regulatory summaries, cross-entity analyses.

**Input:** `$ARGUMENTS` — the question.

## Step 0 — Resolve the target wiki

As in `ingest` Step 0. Defaults when absent: `query.save_type: concept`, `query.commit: branch`.

## Step 1 — Route through the index

Read `<wiki.root>/index.md`. Use the one-line semantic summaries to choose the minimal set of pages;
do not open the whole wiki.

## Step 2 — Read and follow

Open the chosen pages; follow inline wikilinks where a linked page is central to the question.

## Step 3 — Answer, with citations, and write nothing yet

- **Cite inline** for every factual claim: `[[<subdir>/<slug>#<section>|label]]`.
- **Flag gaps**: say what the wiki does not contain rather than speculating, and name what an
  `ingest` would need to add.
- **Flag contradictions**: surface any `status: contradicted` page and which claim currently stands.
- Structure with `##` headings. This is an answer, not a page draft.

## Step 4 — Offer to save

Ask whether to file the synthesis as a permanent page of type `query.save_type`. If declined, stop.

## Step 5 — Plan the page (approval gate)

Slug from the user's title (`lower_snake_case`, five or six words), path
`<wiki.root>/pages/<types[save_type].subdir>/<slug>.md`, the source pages it cites, and any
`required_fields` / `field_enums` the config declares for that type. **Wait for approval.**

## Step 6 — Write the page

Frontmatter: `title`, `type: <save_type>`, `generated-by: query`, `query-date: YYYY-MM-DD`,
`sources: [...]`, `last_updated`, plus the config's required fields. Body: one H1, a short paragraph
saying what question the page answers and which pages it synthesizes, `##` sections following the
answer, every claim cited, and a closing `## Sources Consulted` list. All wikilinks must resolve;
no forward references. Synthesize; never paste.

## Step 7 — Index, log, validate, commit

Add the index entry (Semantic Summary Rule) and the log line. Run
`python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_wiki.py" --root "<root>"   # <root> = the REPO root from Step 0 (git toplevel), never the wiki/ vault folder` until clean. Then per
`query.commit`: `branch` → `git checkout -b wiki-query-<slug>`; commit
`WIKI: saved query synthesis — <slug>`. Do not push. Show `git status`.
