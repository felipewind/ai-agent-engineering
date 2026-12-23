#!/usr/bin/env python3
"""Check the bilingual docs: EN/PT pairs, nav targets, internal links.

Stdlib only. Run from the repository root: python scripts/check_docs.py
Exits non-zero and prints every problem found.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
problems = []

md_files = []
for dirpath, _dirs, files in os.walk(DOCS):
    for name in files:
        if name.endswith(".md"):
            md_files.append(os.path.join(dirpath, name))

# 1. Every English page has a Portuguese sibling and vice versa.
for path in md_files:
    rel = os.path.relpath(path, ROOT)
    if path.endswith(".pt.md"):
        sibling = path[: -len(".pt.md")] + ".md"
    else:
        sibling = path[: -len(".md")] + ".pt.md"
    if not os.path.exists(sibling):
        problems.append(f"missing pair: {rel} has no {os.path.relpath(sibling, ROOT)}")

# 2. Every nav target in mkdocs.yml exists under docs/.
with open(os.path.join(ROOT, "mkdocs.yml"), encoding="utf-8") as fh:
    config = fh.read()
nav = config[config.index("\nnav:"):]
for target in re.findall(r":\s+([a-z0-9_./-]+\.(?:md|html))\s*$", nav, re.M):
    if not os.path.exists(os.path.join(DOCS, target)):
        problems.append(f"nav target missing: docs/{target}")

# 3. Internal Markdown links resolve (code fences and inline code ignored).
for path in md_files:
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    for target in re.findall(r"\]\(([^)]+)\)", text):
        target = target.split("#")[0].split("?")[0].strip("<>")
        if not target or "://" in target or target.startswith(("mailto:", "#")):
            continue
        dest = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if not os.path.exists(dest):
            problems.append(
                f"broken link: {os.path.relpath(path, ROOT)} -> {target}"
            )

if problems:
    print("\n".join(sorted(problems)))
    sys.exit(1)
print(f"OK: {len(md_files)} Markdown pages, pairs, nav and internal links checked.")
