# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
Framework docs linter — the gate that keeps `framework/` from drifting.

Run locally (pre-commit) or in CI. Non-zero exit on any error.

Checks:
  * every content doc has valid frontmatter (all required fields present and
    non-empty; status/category drawn from the controlled vocabularies; owner is
    a free-form name or 'dev-team');
  * the doc lives in the folder its category dictates (catches misfiles);
  * link integrity — every relative Markdown link to a local file resolves
    (repo-wide for `.md` targets and anything under framework/), so a move that
    forgets to update a reference fails the check instead of rotting silently.

    python automation/src/docs/linter.py            # lint, print report, exit 0/1
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from registry import (
    CATEGORY_BY_KEY,
    EXCLUDED_DIRS,
    FRAMEWORK_DIR,
    REPO_ROOT,
    REQUIRED_FIELDS,
    STATUSES,
    content_doc_paths,
    read_doc,
)

_LINK_RE = re.compile(r"\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")


def _rel(p: Path) -> str:
    try:
        return str(p.relative_to(REPO_ROOT)).replace("\\", "/")
    except ValueError:
        return str(p)


def lint_frontmatter() -> list[str]:
    errors: list[str] = []
    for path in content_doc_paths():
        rel = _rel(path)
        fm, _body = read_doc(path)
        if fm is None:
            errors.append(f"{rel}: missing or invalid YAML frontmatter")
            continue

        missing = [f for f in REQUIRED_FIELDS if not fm.get(f)]
        if missing:
            errors.append(f"{rel}: frontmatter missing field(s): {', '.join(missing)}")

        status = fm.get("status")
        if status and status not in STATUSES:
            errors.append(f"{rel}: status {status!r} not in {STATUSES}")
        # owner is free-form (a person's name or 'dev-team'); presence + non-empty
        # is already enforced by the required-fields check above.

        category = fm.get("category")
        if category and category not in CATEGORY_BY_KEY:
            errors.append(f"{rel}: category {category!r} not a known category")
        elif category:
            expected = CATEGORY_BY_KEY[category].folder
            actual = path.parent.name
            if actual != expected:
                errors.append(
                    f"{rel}: category {category!r} expects folder framework/{expected}/, "
                    f"but file is in framework/{actual}/"
                )
    return errors


def _is_local_link(target: str) -> bool:
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    if not target or target.startswith("#"):
        return False
    return not re.match(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:", target)  # skip http:, mailto:, etc.


def _in_framework_scope(referrer: Path, resolved: Path) -> bool:
    """A link is in scope if it lives in framework/ or points into framework/."""
    ref = referrer.resolve()
    in_referrer = FRAMEWORK_DIR in ref.parents
    in_target = FRAMEWORK_DIR in resolved.parents or resolved == FRAMEWORK_DIR
    return in_referrer or in_target


def _check_links_in(path: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for links in one file, scoped to framework docs."""
    errors: list[str] = []
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8", errors="ignore")
    for raw in _LINK_RE.findall(text):
        target = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
        if not _is_local_link(target):
            continue
        clean = target.split("#", 1)[0].split("?", 1)[0]
        if not clean:
            continue
        resolved = (path.parent / clean).resolve()
        # Skip cross-repo references (resolve outside the repo — e.g. a sibling
        # repository); they aren't checkable here.
        try:
            resolved.relative_to(REPO_ROOT)
        except ValueError:
            continue
        if not _in_framework_scope(path, resolved):
            continue
        if resolved.exists():
            continue
        # Doc-to-doc integrity (.md or a directory link) is the gate; a missing
        # non-markdown asset (diagram, image) is advisory, not build-blocking.
        is_doc = clean.endswith(".md") or clean.endswith("/") or Path(clean).suffix == ""
        msg = f"{_rel(path)}: broken {'link' if is_doc else 'asset'} -> {target}"
        (errors if is_doc else warnings).append(msg)
    return errors, warnings


def lint_links() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for path in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        # Archived framework docs are frozen historical snapshots — don't hold their
        # (possibly stale) internal links to the standard the live docs must meet.
        if FRAMEWORK_DIR in path.parents and (EXCLUDED_DIRS & set(path.relative_to(FRAMEWORK_DIR).parts)):
            continue
        e, w = _check_links_in(path)
        errors.extend(e)
        warnings.extend(w)
    return errors, warnings


def main() -> int:
    fm_errors = lint_frontmatter()
    link_errors, link_warnings = lint_links()

    for e in fm_errors:
        print(f"FRONTMATTER  {e}")
    for e in link_errors:
        print(f"LINK         {e}")
    for w in link_warnings:
        print(f"warn LINK    {w}")

    total = len(fm_errors) + len(link_errors)
    if total:
        print(f"\ndocs-lint: FAILED ({len(fm_errors)} frontmatter, {len(link_errors)} link errors, "
              f"{len(link_warnings)} warnings)")
        return 1
    print(f"docs-lint: OK ({len(link_warnings)} warnings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
