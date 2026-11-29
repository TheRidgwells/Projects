#!/usr/bin/env python3
"""Build the site's icon set from assets/img/icon-512.png (the Ridgwell Projects icon, 512 px, transparent), so
phones, tablets, bookmarks and search engines show it rather than a generic globe. Run it by hand when the icon
changes: python scripts/make-icons.py (needs Pillow).

  favicon.ico                         16, 32 and 48 px (PNG inside ICO): browsers and crawlers ask for /favicon.ico
                                      whatever the page says
  apple-touch-icon.png                180 px on the site's dark background (iOS fills transparency with black, and
                                      asks for it at the web root)
  assets/img/icon-32.png              a browser tab icon for browsers that prefer a PNG
  assets/img/icon-192.png             web manifest / Android
  assets/img/icon-maskable-512.png    Android home screens: the icon inside the middle safe zone on the dark
                                      background, so a circle or squircle mask never cuts it

Then run scripts/icon-tags.py (commit.sh does) so every page links them with the current version.

Copyright (c) 2026 The Ridgwell Family. All Rights Reserved.
"""
import io
import struct
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BG = (0x06, 0x10, 0x33)  # --bg in the dark theme (assets/css/style.css)
SRC = Image.open(ROOT / "assets/img/icon-512.png").convert("RGBA")


def render(size: int, scale: float = 1.0, bg=None) -> Image.Image:
    """A size x size image: the icon scaled to `scale` of it and centred, on transparent or a solid colour."""
    im = Image.new("RGBA", (size, size), bg + (255,) if bg else (0, 0, 0, 0))
    w = round(size * scale)
    glyph = SRC.resize((w, w), Image.LANCZOS)
    off = (size - w) // 2
    im.alpha_composite(glyph, (off, off))
    return im.convert("RGB") if bg else im


def png(im: Image.Image) -> bytes:
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def put(rel: str, data: bytes) -> None:
    (ROOT / rel).write_bytes(data)
    print(f"{rel:36}{len(data)} bytes")


put("assets/img/icon-32.png", png(render(32)))
put("assets/img/icon-192.png", png(render(192)))
put("assets/img/icon-maskable-512.png", png(render(512, 0.62, BG)))
put("apple-touch-icon.png", png(render(180, 0.78, BG)))

# ICO: a directory of entries, each pointing at a PNG (every current browser reads these)
images = {size: png(render(size)) for size in (16, 32, 48)}
ico = struct.pack("<HHH", 0, 1, len(images))
offset = 6 + 16 * len(images)
for size, data in images.items():
    ico += struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(data), offset)
    offset += len(data)
put("favicon.ico", ico + b"".join(images.values()))
