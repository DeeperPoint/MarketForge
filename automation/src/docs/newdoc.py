# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
Scaffold a new framework doc in the right folder with valid frontmatter.

    python automation/src/docs/newdoc.py "Mode 3 Orchestration Spec" --category specs
    python automation/src/docs/newdoc.py "Onboarding Guide" --category manuals --owner "Mustafa Uzumeri" \
        --summary "How a sponsor onboards a new vertical."

Creates framework/<category-folder>/<slug>.md, fills frontmatter, and
regenerates the index so the new doc shows up immediately.
"""

from __future__ import annotations

import argparse
import datetime
import re
import sys

import indexer
from registry import (
    CATEGORY_BY_KEY,
    DEFAULT_OWNER,
    FRAMEWORK_DIR,
    STATUSES,
    dump_frontmatter,
)


def slugify(title: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", title.strip().lower()).strip("-")
    return s or "untitled"


def main() -> int:
    ap = argparse.ArgumentParser(description="Scaffold a framework doc.")
    ap.add_argument("title")
    ap.add_argument("--category", required=True, choices=sorted(CATEGORY_BY_KEY))
    ap.add_argument("--owner", default=DEFAULT_OWNER,
                    help="a person's name (e.g. \"Mustafa Uzumeri\") or 'dev-team'")
    ap.add_argument("--status", default="draft", choices=list(STATUSES))
    ap.add_argument("--summary", default="")
    ap.add_argument("--slug", default=None, help="override the auto slug")
    args = ap.parse_args()

    folder = FRAMEWORK_DIR / CATEGORY_BY_KEY[args.category].folder
    folder.mkdir(parents=True, exist_ok=True)
    slug = args.slug or slugify(args.title)
    path = folder / f"{slug}.md"
    if path.exists():
        print(f"refusing to overwrite existing {path}")
        return 1

    frontmatter = {
        "title": args.title,
        "status": args.status,
        "category": args.category,
        "owner": args.owner,
        "updated": datetime.date.today().isoformat(),
        "summary": args.summary or f"TODO: one-line summary of {args.title}.",
    }
    body = (
        "<!-- Copyright (c) 2026 Mustafa Uzumeri. Licensed under CC BY 4.0; see LICENSE. -->\n\n"
        f"# {args.title}\n\n"
        "> Draft — replace this line with the document's opening.\n"
    )
    path.write_text(dump_frontmatter(frontmatter) + body, encoding="utf-8")
    print(f"created {path.relative_to(FRAMEWORK_DIR.parent)}")

    indexer.main()  # regenerate the index so the doc appears now
    print("Next: fill in the content, then commit. The linter will check it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
