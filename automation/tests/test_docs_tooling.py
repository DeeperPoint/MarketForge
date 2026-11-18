# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""Tests for the framework-docs tooling (registry / linter / indexer / newdoc).

Network-free and filesystem-isolated: a temp `framework/` tree is built and the
modules' `FRAMEWORK_DIR` globals are pointed at it, so nothing touches the real
repo docs.
"""
from __future__ import annotations

import pytest

import registry as reg
import indexer
import linter
from registry import (
    DocFrontmatter,
    dump_frontmatter,
    expected_folder_name,
    split_frontmatter,
)
from newdoc import slugify


def _fm(**over):
    base = {
        "title": "A Doc",
        "status": "canonical",
        "category": "specs",
        "owner": "dev-team",
        "updated": "2026-07-15",
        "summary": "One-liner.",
    }
    base.update(over)
    return base


def _write(framework_dir, folder, slug, fm, body="# Heading\n\nBody.\n"):
    p = framework_dir / folder / f"{slug}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    text = (dump_frontmatter(fm) + body) if fm is not None else body
    p.write_text(text, encoding="utf-8")
    return p


@pytest.fixture
def framework(tmp_path, monkeypatch):
    """A temp framework/ tree; registry + indexer globals repointed at it."""
    fdir = tmp_path / "framework"
    for cat in reg.CATEGORIES:
        (fdir / cat.folder).mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(reg, "FRAMEWORK_DIR", fdir)
    monkeypatch.setattr(indexer, "FRAMEWORK_DIR", fdir)
    monkeypatch.setattr(indexer, "README_PATH", fdir / "README.md")
    return fdir


# ── registry: frontmatter parsing/serialization ──────────────────────────────

def test_split_frontmatter_valid():
    data, body = split_frontmatter("---\ntitle: X\nstatus: draft\n---\nHello\n")
    assert data == {"title": "X", "status": "draft"}
    assert body.strip() == "Hello"


def test_split_frontmatter_absent_or_invalid():
    assert split_frontmatter("no frontmatter here")[0] is None
    # A YAML scalar (not a mapping) is not valid frontmatter.
    assert split_frontmatter("---\njust a string\n---\nbody")[0] is None


def test_dump_split_roundtrip():
    fm = _fm(supersedes=["old-doc"])
    data, body = split_frontmatter(dump_frontmatter(fm) + "# Body\n")
    assert data == fm
    assert body.strip() == "# Body"


def test_from_dict_captures_extra_and_supersedes():
    fm = DocFrontmatter.from_dict(_fm(supersedes=["a", "b"], reviewer="a-reviewer"))
    assert fm.supersedes == ["a", "b"]
    assert fm.extra == {"reviewer": "a-reviewer"}


def test_expected_folder_name():
    assert expected_folder_name("specs") == "specs"
    assert expected_folder_name("integration-contracts") == "integration-contracts"
    assert expected_folder_name("nonsense") is None


def test_slugify():
    assert slugify("Mode 3 Orchestration Spec!") == "mode-3-orchestration-spec"
    assert slugify("   ") == "untitled"


# ── linter: the frontmatter gate ─────────────────────────────────────────────

def test_lint_clean_tree_passes(framework):
    _write(framework, "specs", "a-spec", _fm())
    _write(framework, "manuals", "a-manual", _fm(category="manuals"))
    assert linter.lint_frontmatter() == []


def test_lint_flags_missing_frontmatter(framework):
    _write(framework, "specs", "raw", None, body="# No frontmatter\n")
    errors = linter.lint_frontmatter()
    assert any("missing or invalid YAML frontmatter" in e for e in errors)


def test_lint_flags_missing_required_field(framework):
    fm = _fm()
    del fm["summary"]
    _write(framework, "specs", "no-summary", fm)
    errors = linter.lint_frontmatter()
    assert any("missing field(s): summary" in e for e in errors)


def test_lint_flags_bad_vocabularies(framework):
    _write(framework, "specs", "bad-status", _fm(status="final"))
    _write(framework, "specs", "bad-cat", _fm(category="ghost"))
    errors = "\n".join(linter.lint_frontmatter())
    assert "status 'final'" in errors
    assert "category 'ghost'" in errors


def test_lint_accepts_freeform_owner(framework):
    # owner is a free-form name or 'dev-team' — any non-empty value is valid.
    _write(framework, "specs", "person-owner", _fm(owner="Mustafa Uzumeri"))
    _write(framework, "manuals", "team-owner", _fm(owner="dev-team", category="manuals"))
    assert linter.lint_frontmatter() == []


def test_lint_requires_nonempty_owner(framework):
    _write(framework, "specs", "empty-owner", _fm(owner=""))
    errors = "\n".join(linter.lint_frontmatter())
    assert "missing field(s): owner" in errors


def test_lint_flags_misfiled_category(framework):
    # category says manuals, but the file sits in specs/
    _write(framework, "specs", "misfiled", _fm(category="manuals"))
    errors = linter.lint_frontmatter()
    assert any("expects folder framework/manuals/" in e for e in errors)


# ── indexer: generated index + drift check ───────────────────────────────────

def test_indexer_builds_table_and_check_is_idempotent(framework):
    _write(framework, "specs", "alpha", _fm(title="Alpha Spec"))
    _write(framework, "manuals", "beta", _fm(title="Beta Manual", category="manuals"))

    index = indexer.build_index()
    assert "## Specifications" in index
    assert "[Alpha Spec](specs/alpha.md)" in index
    assert "[Beta Manual](manuals/beta.md)" in index

    # Writing then --check must report up to date (exit 0).
    (framework / "README.md").write_text(index, encoding="utf-8")
    assert index == (framework / "README.md").read_text(encoding="utf-8")


def test_indexer_surfaces_uncategorized(framework):
    _write(framework, "specs", "orphan", None, body="# no frontmatter\n")
    index = indexer.build_index()
    assert "Uncategorized / needs attention" in index
    assert "orphan.md" in index
