# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
One-line framework-docs summary for the weekly Slack digest.

Reads the framework/ tree and reports totals by status and category, flagging
anything uncategorized so doc drift surfaces in the same digest as code activity.
"""

from __future__ import annotations

from collections import Counter

from registry import CATEGORY_BY_KEY, content_doc_paths, read_doc


def framework_docs_summary() -> str | None:
    docs = content_doc_paths()
    if not docs:
        return None

    status: Counter[str] = Counter()
    categories: Counter[str] = Counter()
    uncategorized = 0
    for path in docs:
        fm, _ = read_doc(path)
        if not fm or fm.get("category") not in CATEGORY_BY_KEY:
            uncategorized += 1
            continue
        status[str(fm.get("status") or "?")] += 1
        categories[str(fm.get("category"))] += 1

    status_str = ", ".join(f"{n} {s}" for s, n in sorted(status.items()))
    line = (
        f"📚 *Framework docs:* {len(docs)} total ({status_str}) "
        f"across {len(categories)} categories"
    )
    if uncategorized:
        line += f" — ⚠️ {uncategorized} uncategorized (run the docs linter)"
    return line
