<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->

# How this repository is kept

To propose a change, open an issue first for anything larger than a correction. The
[README](README.md) says where help is wanted and how the documents are revised.

## Layout

```text
README.md                 the map of the journey from a wiki to a twin
BUILDING-A-TWIN.md        the index of the suite: every document, stage by stage, with its state
framework/
  manuals/                step-by-step guides (the recipe, the sponsor's guide, the knowledge
                          organization manual, the story form, others)
  specs/                  how the platform works
  process/                how work is decided: alternative routes, the design discipline
  reference/              what there is to decide for a market, what a host needs, the estimate
  integration-contracts/  the fixed interfaces between the three engines
notices/                  gaps found between the method and the engines, for their developers
verticals/_template/      the intake form and folder layout for a new market
demo-ui/                  a small reference front end for the engine
docs/overview/            an introduction for a first-time reader
plugins/deeperpoint-wiki/ the wiki engine, installed as a Claude Code plugin from this repository
automation/src/docs/      the tooling that keeps framework/ organised
```

- **Every document in `framework/` carries a label** (title, status, owner, date, summary) and sits
  in the folder its category names. [`framework/README.md`](framework/README.md) is generated from
  those labels; do not edit it by hand. See
  [`framework/manuals/framework-docs-guide.md`](framework/manuals/framework-docs-guide.md).
- **`status: draft` means what it says.** Most of the guides are drafts written from one or two
  builds. They are revised after each build, and each revision says what the previous one got wrong.
- **Installation, configuration, APIs and feature lists** are in each engine's own README. This
  repository does not repeat them.

## Checks

Three checks run on every pull request: the index is current, links between documents resolve, and
the publication guard (`automation/src/docs/guard.py`) finds no credential, address or private
reference. To run them locally:

```bash
pip install pyyaml
python automation/src/docs/indexer.py --check
python automation/src/docs/linter.py
python automation/src/docs/guard.py
```
