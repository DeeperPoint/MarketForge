---
name: lint
description: Run structural validation and an LLM semantic audit across the DeeperPoint wiki in the CURRENT repo — broken links, frontmatter and enum errors, then a randomized batch review for contradictions, duplicate concepts, missing cross-references and orphan pages. Use when the user wants to check, audit, lint or clean up a wiki. Reads wiki.config.yaml.
---

<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE. -->

# lint — structural check, then a semantic audit

## Step 0 — Resolve the target wiki

Exactly as in `ingest` Step 0: git toplevel is the root; read `wiki.config.yaml` or **STOP**;
announce `Target wiki: **<wiki.name>**`. Defaults when absent: `lint.prompt: null`,
`lint.batch: {min: 5, max: 8, from: [concepts, entities]}`, `lint.commit: branch`.

## Step 1 — Structural validation

```bash
python "${CLAUDE_PLUGIN_ROOT}/scripts/validate_wiki.py" --root "<root>"   # <root> = the REPO root from Step 0 (git toplevel), never the wiki/ vault folder
```

Fix every error in place (slug format, frontmatter, `required_fields`, `field_enums`, wikilinks)
and re-run until it passes. Do not proceed to the audit on a failing validator.

## Step 2 — Select a random batch

To defeat anchoring and ingestion-order bias, pick `lint.batch.min`–`lint.batch.max` pages at random
from the subdirs in `lint.batch.from` (only those that exist in this wiki). Load them with their
frontmatter, plus `<wiki.root>/index.md`.

## Step 3 — Audit

If `lint.prompt` names a file, use it as the system prompt with `WIKI_INDEX` and `PAGES_BATCH`
filled in. Otherwise apply this checklist:

- **Contradictions** — a rule, value, date or claim on page A that page B contradicts; name both
  and the discrepancy.
- **Redundancy** — two pages describing one concept under different names; propose the merge target.
- **Link gaps** — a page mentions a term that has its own page (per the index) but does not link it.
- **Orphans** — pages with no inbound links.
- **Evidence discipline** — where the config declares an `evidence_class` enum, a concept page
  resting only on the weakest class.

Emit findings as structured YAML (`contradictions`, `consolidation`, `link_gaps`, `orphans`),
each with the pages, the observation and the proposed edit.

## Step 4 — Present and wait

Show the findings and proposed corrections. **Wait for approval before editing.**

## Step 5 — Execute and commit

Apply the approved edits; on a contradiction with `authority.primacy_document` set, add the
`### Contradiction` block and `status: contradicted`; with it null, record the disagreement. Add a
log line. Re-run the validator. Then per `lint.commit`: `branch` → `git checkout -b wiki-lint-audit`
and commit `WIKI: semantic lint audit`; `current` → commit on the current branch. Do not push. Show
`git status`.
