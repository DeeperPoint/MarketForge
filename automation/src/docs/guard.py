# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""
Publication guard for this repository.

This repository is public. The guard fails a commit or a pull request when a
file carries something that should not be published: a credential, an email
address, a private network address, or a term from a private list.

Two sets of patterns are checked:

1. The built-in patterns below, which are generic and safe to publish.
2. An optional private list, one regular expression per line, read from the
   file named by --terms or by the environment variable GUARD_TERMS_FILE, or
   passed inline in the environment variable GUARD_TERMS (newline separated).
   The private list names things that must not appear, so the list itself is
   never committed here. In CI it is supplied as a repository secret.

Usage:
    python automation/src/docs/guard.py                # check the whole tree
    python automation/src/docs/guard.py path1 path2    # check given files
    python automation/src/docs/guard.py --terms /path/to/private-terms.txt

Exit status is 1 if anything is found. A line can be exempted by ending it
with the marker  guard: allow  (in a comment), which should be rare and
reviewed.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

TEXT_SUFFIXES = {
    ".md", ".html", ".htm", ".yaml", ".yml", ".py", ".js", ".css", ".sh",
    ".json", ".toml", ".txt", ".cfg", ".ini", ".example", "",
}
SKIP_DIRS = {".git", ".venv", "__pycache__", "node_modules"}
ALLOW_MARKER = "guard: allow"

# name -> pattern. Generic only: nothing here identifies a person or a project.
BUILTIN: dict[str, str] = {
    "email address": r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}",
    "private IPv4 address": r"\b(10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b",
    "OpenRouter key": r"sk-or-v1-[A-Za-z0-9]{20,}",
    "Anthropic key": r"sk-ant-[A-Za-z0-9_-]{20,}",
    "OpenAI key": r"sk-(proj-)?[A-Za-z0-9_-]{32,}",
    "GitHub token": r"gh[pousr]_[A-Za-z0-9]{30,}",
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "Google API key": r"AIza[0-9A-Za-z_-]{30,}",
    "private key block": r"BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY",
    "Slack webhook": r"hooks\.slack\.com/services/[A-Za-z0-9/]{20,}",
    "all rights reserved": r"All rights reserved",
    "local user path": r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+|/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/",
}

# Placeholders that documentation is allowed to show.
PLACEHOLDER = re.compile(r"your[_-]|example\.(com|org)|\.\.\.|<[^>]+>|xxxx", re.IGNORECASE)


def load_private_terms(path: str | None) -> dict[str, str]:
    lines: list[str] = []
    path = path or os.environ.get("GUARD_TERMS_FILE")
    if path and Path(path).is_file():
        lines += Path(path).read_text(encoding="utf-8").splitlines()
    inline = os.environ.get("GUARD_TERMS")
    if inline:
        lines += inline.splitlines()
    terms: dict[str, str] = {}
    for i, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        terms[f"private term {i}"] = line
    return terms


def iter_files(args: list[str]) -> list[Path]:
    if args:
        return [Path(a).resolve() for a in args if Path(a).is_file()]
    out: list[Path] = []
    for p in sorted(REPO_ROOT.rglob("*")):
        if not p.is_file():
            continue
        if SKIP_DIRS & set(p.relative_to(REPO_ROOT).parts):
            continue
        if p.suffix.lower() in TEXT_SUFFIXES:
            out.append(p)
    return out


def check_file(path: Path, patterns: dict[str, re.Pattern[str]], private: set[str]) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return []
    is_guard = path.resolve() == Path(__file__).resolve()
    findings: list[str] = []
    try:
        rel = path.relative_to(REPO_ROOT)
    except ValueError:
        rel = path
    for n, line in enumerate(text.splitlines(), 1):
        if ALLOW_MARKER in line:
            continue
        for name, rx in patterns.items():
            m = rx.search(line)
            if not m:
                continue
            if is_guard and name not in private:
                continue  # this file defines the built-in patterns
            if name not in private and name != "all rights reserved" and PLACEHOLDER.search(m.group(0)):
                continue
            # Never echo the matched text for a private term or a credential.
            findings.append(f"{rel}:{n}: {name}")
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--terms", help="file of private patterns, one regular expression per line")
    ns = ap.parse_args()

    private = load_private_terms(ns.terms)
    patterns = {name: re.compile(rx) for name, rx in BUILTIN.items()}
    patterns.update({name: re.compile(rx, re.IGNORECASE) for name, rx in private.items()})

    findings: list[str] = []
    files = iter_files(ns.files)
    for f in files:
        findings += check_file(f, patterns, set(private))

    if findings:
        print("\n".join(findings))
        print(f"\nguard: FAILED ({len(findings)} finding(s) in {len(files)} file(s) checked)")
        return 1
    note = "" if private else " (built-in patterns only; no private list supplied)"
    print(f"guard: OK ({len(files)} file(s) checked){note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
