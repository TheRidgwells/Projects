#!/usr/bin/env python3
"""Write the icon set's five tags into every page's <head>, with ?v=<VERSION.md> so phones and browsers pick up a
new icon after a release instead of a cached old one. The site is static, so this is how every page gets the same
tags: commit.sh / commit.bat run it before each release commit, and tests/site.test.js checks the result.
Run by hand: python scripts/icon-tags.py

Copyright (c) 2026 The Ridgwell Family. All Rights Reserved.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = (ROOT / "VERSION.md").read_text(encoding="utf-8").strip()
TAGS = "\n".join([
    f'<link rel="icon" href="/favicon.ico?v={VERSION}" sizes="48x48">',
    f'<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png?v={VERSION}">',
    f'<link rel="icon" type="image/png" sizes="192x192" href="/assets/img/icon-192.png?v={VERSION}">',
    f'<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png?v={VERSION}">',
    f'<link rel="manifest" href="/site.webmanifest?v={VERSION}">',
])
OLD = re.compile(r'[ \t]*<link rel="(?:icon|apple-touch-icon|manifest)"[^>]*>\r?\n')

changed = 0
for page in sorted(ROOT.rglob("*.html")):
    if any(part in (".git", "node_modules", "tests") for part in page.relative_to(ROOT).parts):
        continue
    text = page.read_text(encoding="utf-8")
    m = OLD.search(text)
    if not m:
        raise SystemExit(f"{page.relative_to(ROOT)}: no icon tags to replace (add them to its <head> first)")
    indent = re.match(r"[ \t]*", m.group(0)).group(0)  # keep the page's own indentation
    block = "".join(indent + line + "\n" for line in TAGS.split("\n"))
    new = OLD.sub("", text[:m.start()] + "\x00" + text[m.start():]).replace("\x00", block, 1)
    if new != text:
        page.write_text(new, encoding="utf-8", newline="")
        changed += 1
print(f"icon tags (v{VERSION}): {changed} page(s) updated")
