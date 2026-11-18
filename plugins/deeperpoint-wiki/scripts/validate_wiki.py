# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.

"""
LLM Wiki Validator — config-driven.

Validates the structure of an LLM-maintained DeeperPoint wiki against the
per-wiki `wiki.config.yaml` at the repository root:
  1. Enforces lower_snake_case filenames.
  2. Ensures pages carry valid YAML frontmatter meeting the config's per-type rules.
  3. Verifies that all [[wiki-links]] resolve to actual pages.
  4. Warns on a missing index/log.

The wiki's identity — its root path, the allowed page types, their
subdirectories, and any per-type required fields or field enums — lives entirely
in `wiki.config.yaml`. This script is therefore IDENTICAL across every DeeperPoint
wiki install; only the config differs. Do not fork it per wiki — change the config.

Usage:
    python scripts/validate_wiki.py [path/to/wiki.config.yaml]
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

# 2026-09-20: this validator ships inside the deeperpoint-wiki plugin and runs against ANY wiki
# repo, so the root is an argument (default: the git toplevel of the current directory), not the
# location of this file. The validation logic below is byte-for-byte the shared engine's.
SLUG_RE = re.compile(r"^[a-z0-9_]+$")
LINK_RE = re.compile(r"\[\[(.*?)\]\]")
# Frontmatter block, tolerating a single leading HTML comment (e.g. a copyright line).
FRONTMATTER_RE = re.compile(r"^(?:<!--.*?-->\s*\n)?---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def log_error(file_path, msg: str) -> None:
    print(f"ERROR: {file_path}: {msg}", file=sys.stderr)


def load_config(config_path: Path) -> dict:
    """Load and minimally schema-check wiki.config.yaml. Exits(2) on a bad config."""
    if not config_path.exists():
        print(f"ERROR: config not found: {config_path}", file=sys.stderr)
        sys.exit(2)
    with config_path.open(encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh) or {}
    if not isinstance(cfg.get("wiki"), dict) or not cfg["wiki"].get("root"):
        print(f"ERROR: {config_path}: missing required 'wiki.root'.", file=sys.stderr)
        sys.exit(2)
    types = cfg.get("types")
    if not isinstance(types, dict) or not types:
        print(f"ERROR: {config_path}: missing required 'types' mapping.", file=sys.stderr)
        sys.exit(2)
    for tname, spec in types.items():
        if not isinstance(spec, dict) or not spec.get("subdir"):
            print(f"ERROR: {config_path}: type '{tname}' must define a 'subdir'.", file=sys.stderr)
            sys.exit(2)
    return cfg


def validate_wiki(cfg: dict, repo_root: Path) -> bool:
    wiki_dir = repo_root / cfg["wiki"]["root"]
    pages_dir = wiki_dir / "pages"
    index_file = wiki_dir / "index.md"
    log_file = wiki_dir / "log.md"

    types = cfg["types"]
    allowed_types = set(types)
    allowed_subdirs = {spec["subdir"] for spec in types.values()}

    if not wiki_dir.exists() or not pages_dir.exists():
        print(f"ERROR: {wiki_dir} or {pages_dir} does not exist.")
        return False

    errors = 0
    all_files = {}  # slug (e.g. 'concepts/surface_finish') -> Path

    # Extra pages roots whose slugs count as link targets (config `wiki.link_roots`, relative to the
    # repo root). A vault layered over another wiki — a twin's knowledge/local/ over its pinned
    # knowledge/wiki/ — declares the upstream pages here, so "links go up" validates without the
    # engine learning about layers. Those pages are NOT validated, only known.
    link_targets: set[str] = set()
    for lr in cfg["wiki"].get("link_roots") or []:
        lr_dir = (repo_root / lr).resolve()
        if not lr_dir.is_dir():
            print(f"WARNING: link_roots entry not found: {lr}")
            continue
        for md in lr_dir.rglob("*.md"):
            link_targets.add(f"{md.parent.relative_to(lr_dir).as_posix()}/{md.stem}".lstrip("/"))

    # 1. Collect files; validate naming and placement.
    for root, _, files in os.walk(pages_dir):
        for file in files:
            if not file.endswith(".md"):
                continue
            path = Path(root) / file
            stem = path.stem

            if not SLUG_RE.match(stem):
                log_error(path, f"Filename stem '{stem}' must be lower_snake_case.")
                errors += 1

            try:
                sub_cat = path.parent.relative_to(pages_dir).as_posix()
            except ValueError:
                sub_cat = ""
            top_dir = Path(sub_cat).parts[0] if sub_cat else ""

            if top_dir not in allowed_subdirs:
                log_error(
                    path,
                    f"File must be under one of {sorted(allowed_subdirs)}. "
                    f"Found top-level: '{top_dir}' (full: '{sub_cat}').",
                )
                errors += 1

            slug = f"{sub_cat}/{stem}" if sub_cat else stem
            all_files[slug] = path

    # 2. Validate frontmatter and links.
    for slug, path in all_files.items():
        content = path.read_text(encoding="utf-8")

        fm_match = FRONTMATTER_RE.match(content)
        if not fm_match:
            log_error(path, "Missing YAML frontmatter block (---).")
            errors += 1
            continue

        try:
            metadata = yaml.safe_load(fm_match.group(1))
        except Exception as e:
            log_error(path, f"Invalid YAML in frontmatter: {e}")
            errors += 1
            continue

        if not isinstance(metadata, dict):
            log_error(path, "Frontmatter must be a key-value dictionary.")
            errors += 1
            continue

        if not metadata.get("title"):
            log_error(path, "Missing 'title' field in frontmatter.")
            errors += 1

        type_ = metadata.get("type")
        if type_ not in allowed_types:
            log_error(path, f"'type' must be one of {sorted(allowed_types)}. Found: '{type_}'.")
            errors += 1
        else:
            # Per-type frontmatter rules, declared in the config.
            spec = types[type_]
            for field in spec.get("required_fields") or []:
                if not metadata.get(field):
                    log_error(path, f"'{type_}' pages must define '{field}' in frontmatter.")
                    errors += 1
            for field, allowed_values in (spec.get("field_enums") or {}).items():
                if metadata.get(field) not in set(allowed_values):
                    log_error(
                        path,
                        f"'{type_}' field '{field}' must be one of {allowed_values}. "
                        f"Found: '{metadata.get(field)}'.",
                    )
                    errors += 1

        # Wikilinks in the body.
        body = content[fm_match.end():]
        for link in LINK_RE.findall(body):
            target = link.replace(r"\|", "|").split("|")[0].split("#")[0].strip()
            for prefix in ("wiki/pages/", "wiki/"):
                if target.startswith(prefix):
                    target = target[len(prefix):]
                    break
            if target.endswith(".md"):
                log_error(path, f"Wiki link [[{link}]] must not include a '.md' extension.")
                errors += 1
                continue
            if "../" in target or "./" in target:
                log_error(path, f"Wiki link [[{link}]] must use clean category paths, not relative paths.")
                errors += 1
                continue
            if target in ("index", "log"):
                continue
            if target not in all_files and target not in link_targets:
                log_error(path, f"Broken wiki link: [[{link}]] does not resolve to any existing page.")
                errors += 1

    # 3. Index/log presence (warnings only).
    if not index_file.exists():
        print(f"WARNING: {index_file} not found.")
    if not log_file.exists():
        print(f"WARNING: {log_file} not found.")

    if errors:
        print(f"\nValidation failed with {errors} error(s).")
        return False
    print("\nValidation passed. Wiki is clean!")
    return True


def default_root() -> Path:
    """The wiki being validated: the nearest directory at or above cwd that holds wiki.config.yaml,
    searched no higher than the git toplevel. A stand-alone wiki resolves to its repo root; a vault
    nested inside another repo (a twin's knowledge/local/, a merged view) resolves to the vault.
    Falls back to the git toplevel, then to cwd, so the missing-config error names the right place."""
    cwd = Path.cwd().resolve()
    top = None
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True
        ).stdout.strip()
        if out:
            top = Path(out).resolve()
    except (OSError, subprocess.CalledProcessError):
        pass
    for d in [cwd, *cwd.parents]:
        if (d / "wiki.config.yaml").exists():
            return d
        if top is not None and d == top:
            break
    return top or cwd


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate a DeeperPoint wiki against its wiki.config.yaml.")
    ap.add_argument("config_positional", nargs="?", help="config path (legacy positional form)")
    ap.add_argument("--root", type=Path, default=None, help="wiki repo root (default: git toplevel of cwd)")
    ap.add_argument("--config", type=Path, default=None, help="config path (default: <root>/wiki.config.yaml)")
    args = ap.parse_args(argv)
    root = (args.root or default_root()).resolve()
    cfg_path = args.config or (Path(args.config_positional) if args.config_positional else root / "wiki.config.yaml")
    ok = validate_wiki(load_config(cfg_path), root)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
