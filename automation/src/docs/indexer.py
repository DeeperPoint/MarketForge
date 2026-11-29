# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
Framework docs indexer — regenerates `framework/README.md` from frontmatter.

The index is generated, never hand-edited: run this (or let the pre-commit hook
run it) after adding or changing a doc and the table can't go stale.

    python automation/src/docs/indexer.py            # rewrite framework/README.md
    python automation/src/docs/indexer.py --check    # exit 1 if README is out of date (CI)
"""

from __future__ import annotations

import sys
from pathlib import Path

from registry import (
    CATEGORIES,
    FRAMEWORK_DIR,
    content_doc_paths,
    read_doc,
)

README_PATH = FRAMEWORK_DIR / "README.md"

_HEADER = """<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->
<!-- GENERATED FILE — do not edit by hand. Run: python automation/src/docs/indexer.py -->

# MarketForge Framework — Shared Design Content

Design artifacts shared across all verticals — specs, manuals, process docs, and
integration contracts that apply regardless of which thin market is being built.
Docs are grouped by purpose; each carries frontmatter (`status`, `owner`,
`updated`) and this index is regenerated from it.

**Add a doc:** `python automation/src/docs/newdoc.py "Title" --category <category>` —
it scaffolds the file in the right folder with valid frontmatter, then this index
picks it up.
"""

# Guides that belong to the series but are housed outside `framework/`, with the
# reason each one lives where it does. Kept here rather than as stub files so the
# index can name them without creating a second copy that would drift.
_ELSEWHERE = """
## Guides housed outside `framework/`

Part of the guide series, deliberately not in this folder. **Each is listed here so the
series is findable from one place, and linked rather than copied** — a guide restated in
two locations will disagree, and the reader who hits the wrong one first gets the stale
answer.

| Document | For | Why it lives there |
|---|---|---|
| [`BUILDING-A-TWIN.md`](../BUILDING-A-TWIN.md) | sponsor + developer | The index of the suite: every document, stage by stage, with its state. It indexes this folder, so it cannot live inside it |
| [`plugins/deeperpoint-wiki/`](../plugins/deeperpoint-wiki/README.md) | developer | The wiki engine, with the charter and scan skills and their forms (the charter template, the question bank, the scan and check briefs). It is installed as a plugin from there |
"""

_FOOTER = """
## Relationship to Verticals

Each vertical's `implementation-plan.md` references these framework documents
rather than duplicating them. When a framework spec changes, every vertical
inherits the update.
"""


def _rows_for(category_key: str) -> list[tuple[str, str, str, str, str]]:
    rows: list[tuple[str, str, str, str, str]] = []
    for path in content_doc_paths():
        fm, _ = read_doc(path)
        if not fm or fm.get("category") != category_key:
            continue
        rel = str(path.relative_to(FRAMEWORK_DIR)).replace("\\", "/")
        title = str(fm.get("title") or path.stem)
        status = str(fm.get("status") or "?")
        owner = str(fm.get("owner") or "?")
        summary = str(fm.get("summary") or "").replace("|", "\\|")
        rows.append((title, rel, status, owner, summary))
    rows.sort(key=lambda r: r[0].lower())
    return rows


def _uncategorized() -> list[str]:
    known = {c.key for c in CATEGORIES}
    out: list[str] = []
    for path in content_doc_paths():
        fm, _ = read_doc(path)
        rel = str(path.relative_to(FRAMEWORK_DIR)).replace("\\", "/")
        if not fm:
            out.append(f"{rel} (no frontmatter)")
        elif fm.get("category") not in known:
            out.append(f"{rel} (unknown category: {fm.get('category')!r})")
    return out


def build_index() -> str:
    parts = [_HEADER]
    for cat in CATEGORIES:
        rows = _rows_for(cat.key)
        parts.append(f"\n## {cat.title}\n\n{cat.blurb}\n")
        if not rows:
            parts.append("_None yet._\n")
            continue
        parts.append("| Document | Status | Owner | Summary |")
        parts.append("|---|---|---|---|")
        for title, rel, status, owner, summary in rows:
            parts.append(f"| [{title}]({rel}) | {status} | {owner} | {summary} |")
        parts.append("")

    uncategorized = _uncategorized()
    if uncategorized:
        parts.append("\n## ⚠️ Uncategorized / needs attention\n")
        parts.append("These files are missing frontmatter or use an unknown category "
                     "(fix with `newdoc` conventions; the linter fails on these):\n")
        for item in uncategorized:
            parts.append(f"- `{item}`")
        parts.append("")

    parts.append(_ELSEWHERE)
    parts.append(_FOOTER)
    return "\n".join(parts).rstrip() + "\n"


def main() -> int:
    check = "--check" in sys.argv
    generated = build_index()
    current = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
    if check:
        if generated != current:
            print("docs-index: OUT OF DATE — run `python automation/src/docs/indexer.py`")
            return 1
        print("docs-index: up to date")
        return 0
    README_PATH.write_text(generated, encoding="utf-8")
    print(f"docs-index: wrote {README_PATH.relative_to(FRAMEWORK_DIR.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
