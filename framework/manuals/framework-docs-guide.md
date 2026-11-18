---
title: Framework Docs — A Simple Guide
status: canonical
category: manuals
owner: dev-team
updated: '2026-07-26'
summary: Guide to how the framework/ documents are organized and how to add one.
---

# Framework Docs — A Simple Guide

This explains how the documents in the `framework/` folder are
organized and how to add a new one. 

## The idea in one sentence

Instead of one big pile of markdown files, every document now lives in a folder
that matches its **purpose**, carries a small **label** at the top that says what
it is, and shows up automatically in a **table of contents** — so the collection
stays tidy on its own and nothing gets lost.

## The folders (organized by purpose)

Each document goes in exactly one of these, based on what kind of document it is:

| Folder | What goes here |
|---|---|
| `specs/` | **Specifications** — the authoritative "how it works" for the platform. |
| `manuals/` | **Manuals & guides** — step-by-step how-tos for building and running (this guide lives here). |
| `process/` | **Process & governance** — how work moves and is decided (worklists, promotion rules, ledgers). |
| `reference/` | **Reference** — summaries and background that other documents point to. |
| `integration-contracts/` | **Integration contracts** — how CommonContext, ClientSynth, and Cosolvent talk to each other. |

## The label at the top of every document

Every document starts with a small block (called "frontmatter") between two
`---` lines. It's just a few labels that describe the document:

```yaml
---
title: Mode 2 Admin Manual
status: canonical        # draft, canonical, or deprecated
category: manuals        # which folder it belongs to
owner: Mustafa Uzumeri   # a person's name, or 'dev-team'
updated: '2026-07-26'
summary: One line describing the document — this shows up in the table of contents.
---
```

- **title** — the document's name.
- **status** — `draft` (work in progress), `canonical` (the current official version), or `deprecated` (kept for history, no longer used).
- **category** — which of the five folders above it belongs to.
- **owner** — who's responsible: a person's name (e.g. `Mustafa Uzumeri`) or `dev-team`.
- **updated** — the date it was last changed.
- **summary** — one sentence; this is what people see in the table of contents.

That's the whole contract. If a document has a correct label block and sits in
the folder its `category` names, it's valid.

## How to add a new document

**Option A — the guided way (recommended).** If you're comfortable running one
command in a terminal, this does everything for you — creates the file in the
right folder with a ready-made label block, and refreshes the table of contents:

```
python automation/src/docs/newdoc.py "My New Document Title" --category specs --owner dev-team --summary "One line about it."
```

Then just open the file it created and write the body.

**Option B — copy an existing one.** Open any document in the right folder, copy
its label block, paste it at the top of your new file, and edit the values. Save
it into the matching folder.

Either way, you only ever fill in a few labels — the rest is automatic.

## What happens automatically (the safety net)

You don't have to keep anything in sync by hand:

- **The table of contents updates itself.** `framework/README.md` is generated
  from the labels, so it's always current — never edit it by hand.
- **A checker catches mistakes before they land.** If a document is missing a
  label, is in the wrong folder, or has a broken link to another document, the
  check fails and tells you exactly what's wrong. This runs automatically when
  changes are saved to the project and again on GitHub — so a messy or broken
  document simply can't slip in.

Practically, this means: **you can't accidentally break the organization.** The
worst that happens is the checker asks you to fix a label, and it points at the
exact line.

## Where to look first

Open **`framework/README.md`** — it's the always-current table of contents,
grouped by the folders above, with each document's one-line summary. Start there
to find anything.

## One-time setup (for whoever runs the project locally)

To turn on the automatic "check before saving" locally, run this once in the
project folder (a developer can do it):

```
pip install pre-commit && pre-commit install
```

After that, the checks run on their own. On GitHub they always run, with or
without this step.
