#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Fevzi Ege Yurtsevenler (AltaySec)
"""Rename the benchmark everywhere with one command.

    python tools/rename.py NewName            # slug becomes newname
    python tools/rename.py NewName new-slug

Replaces the current NAME and SLUG from meta.py in every text file of the repository,
including hf/ (card and data files). Data hashes do not change: they cover message
content only.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from meta import NAME, SLUG  # noqa: E402

SKIP_DIRS = {".git", "sources", "__pycache__", ".venv"}
TEXT_EXT = {".py", ".md", ".json", ".jsonl", ".cff", ".txt", ".yaml", ".yml", ""}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    new_name = sys.argv[1]
    new_slug = sys.argv[2] if len(sys.argv) > 2 else new_name.lower()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9-]*", new_name) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", new_slug):
        sys.exit("use letters, digits and dashes only")
    changed = 0
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            if os.path.splitext(f)[1] not in TEXT_EXT:
                continue
            try:
                s = open(p, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            t = s.replace(NAME, new_name).replace(SLUG, new_slug)
            if t != s:
                open(p, "w", encoding="utf-8").write(t)
                changed += 1
            if SLUG in f or NAME in f:
                os.rename(p, os.path.join(d, f.replace(NAME, new_name).replace(SLUG, new_slug)))
    print(f"{NAME} -> {new_name}, {SLUG} -> {new_slug}: {changed} files changed")


if __name__ == "__main__":
    main()
