# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
Single source of truth for the MarketForge `framework/` document taxonomy.

The indexer, the linter, and the `newdoc` scaffolder all import from here so the
categories, folder layout, and frontmatter contract can never drift apart.

Framework docs are organized by *purpose* into category subfolders, and every
doc carries YAML frontmatter that makes it self-describing:

    ---
    title: Mode 2 Admin Manual
    status: canonical        # draft | canonical | deprecated
    category: manuals
    owner: Mustafa Uzumeri   # a person's name, or 'dev-team'
    updated: 2026-07-13
    summary: One-line description shown in the auto-generated index.
    ---
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

# Repo root is two levels up from automation/src/.
REPO_ROOT = Path(__file__).resolve().parents[3]
FRAMEWORK_DIR = REPO_ROOT / "framework"

REQUIRED_FIELDS = ("title", "status", "category", "owner", "updated", "summary")
STATUSES = ("draft", "canonical", "deprecated")
# `owner` is free-form: a person's name (e.g. "Mustafa Uzumeri") or the literal
# "dev-team". It is required and must be non-empty, but not drawn from a fixed list.
DEFAULT_OWNER = "Mustafa Uzumeri"


@dataclass(frozen=True)
class Category:
    key: str
    folder: str
    title: str
    blurb: str


# Ordered — this is also the section order in the generated index.
CATEGORIES: tuple[Category, ...] = (
    Category("specs", "specs", "Specifications",
             "Canonical specs — the authoritative 'how it works' for the platform."),
    Category("manuals", "manuals", "Manuals & Guides",
             "Operator and adopter how-tos — step-by-step for building and running."),
    Category("process", "process", "Process & Governance",
             "How work moves and is decided — promotion discipline, worklists, ledgers."),
    Category("reference", "reference", "Reference",
             "Summaries, compendia, and background that other docs point to."),
    Category("integration-contracts", "integration-contracts", "Integration Contracts",
             "Interface specs between CommonContext, ClientSynth, and Cosolvent."),
)

CATEGORY_BY_KEY: dict[str, Category] = {c.key: c for c in CATEGORIES}
CATEGORY_FOLDERS: dict[str, str] = {c.key: c.folder for c in CATEGORIES}

# Files at the framework/ root that are structural, not content (never linted for
# frontmatter, never moved — the indexer owns them).
INDEX_FILENAMES = {"README.md"}

# Subfolders whose docs are excluded from the taxonomy (not linted, not indexed).
# `archive/` holds superseded docs kept for history — they are intentionally
# frozen and need no frontmatter or index entry.
EXCLUDED_DIRS = {"archive"}

_FRONTMATTER_RE = re.compile(r"^﻿?---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)


@dataclass
class DocFrontmatter:
    title: str
    status: str
    category: str
    owner: str
    updated: str
    summary: str
    supersedes: list[str] = field(default_factory=list)
    extra: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DocFrontmatter":
        known = {"title", "status", "category", "owner", "updated", "summary", "supersedes"}
        return cls(
            title=str(data.get("title", "")),
            status=str(data.get("status", "")),
            category=str(data.get("category", "")),
            owner=str(data.get("owner", "")),
            updated=str(data.get("updated", "")),
            summary=str(data.get("summary", "")),
            supersedes=list(data.get("supersedes", []) or []),
            extra={k: v for k, v in data.items() if k not in known},
        )


def split_frontmatter(text: str) -> tuple[dict[str, Any] | None, str]:
    """Return (frontmatter_dict, body). frontmatter is None if absent/invalid."""
    m = _FRONTMATTER_RE.match(text)
    if not m:
        return None, text
    try:
        data = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return None, text
    if not isinstance(data, dict):
        return None, text
    return data, m.group(2)


def read_doc(path: Path) -> tuple[dict[str, Any] | None, str]:
    return split_frontmatter(path.read_text(encoding="utf-8"))


def dump_frontmatter(data: dict[str, Any]) -> str:
    """Serialize a frontmatter dict to a `---`-delimited YAML block."""
    body = yaml.safe_dump(data, sort_keys=False, allow_unicode=True).rstrip()
    return f"---\n{body}\n---\n"


def content_doc_paths() -> list[Path]:
    """Every framework content doc (excludes generated README index files and
    archived docs)."""
    out: list[Path] = []
    for p in sorted(FRAMEWORK_DIR.rglob("*.md")):
        if p.name in INDEX_FILENAMES:
            continue
        # `<doc>.log.md` is a document's sibling revision log (written by the
        # /revise workflow). It is a record of the doc, not a doc: no
        # frontmatter, no index entry.
        if p.name.endswith(".log.md"):
            continue
        if EXCLUDED_DIRS & set(p.relative_to(FRAMEWORK_DIR).parts):
            continue
        out.append(p)
    return out


def expected_folder_name(category: str) -> str | None:
    cat = CATEGORY_BY_KEY.get(category)
    return cat.folder if cat else None
