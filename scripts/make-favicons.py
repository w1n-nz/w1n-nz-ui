#!/usr/bin/env python3
"""Regenerate favicon.ico and apple-touch-icon.png from the shape in favicon.svg.

Run it from the repo root after changing the colours or the shape (edit both here and in favicon.svg):

    python3 scripts/make-favicons.py

It needs nothing but the Python standard library, and writes into src/lib/assets/. This is a tool for
whoever maintains the icons; it is not an npm script and is not shipped with the package.
"""
import pathlib
import struct
import zlib

BRAND = (0x25, 0x63, 0xEB)  # the theme's --color-brand
DOT = (0xFF, 0xFF, 0xFF)
SUPERSAMPLE = 4

OUT = pathlib.Path(__file__).resolve().parent.parent / "src" / "lib" / "assets"


def render(size, rounded):
    """RGBA bytes for a size x size icon: a brand-coloured square with a white dot (the viewBox is 32 x 32)."""
    big = size * SUPERSAMPLE
    corner = 7 / 32 * big if rounded else 0
    dot_r = 6 / 32 * big
    mid = big / 2
    samples = SUPERSAMPLE * SUPERSAMPLE
    rows = bytearray()
    for y in range(size):
        rows.append(0)  # PNG filter type: none
        for x in range(size):
            a = r = g = b = 0.0
            for sy in range(SUPERSAMPLE):
                for sx in range(SUPERSAMPLE):
                    px = x * SUPERSAMPLE + sx + 0.5
                    py = y * SUPERSAMPLE + sy + 0.5
                    dx = max(corner - px, px - (big - corner), 0)
                    dy = max(corner - py, py - (big - corner), 0)
                    if dx * dx + dy * dy > corner * corner:
                        continue  # outside the rounded corner: transparent
                    colour = DOT if (px - mid) ** 2 + (py - mid) ** 2 <= dot_r**2 else BRAND
                    a += 1
                    r += colour[0]
                    g += colour[1]
                    b += colour[2]
            if a:
                rows += bytes((round(r / a), round(g / a), round(b / a), round(255 * a / samples)))
            else:
                rows += bytes((0, 0, 0, 0))
    return bytes(rows)


def png(size, rounded):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)  # 8-bit RGBA
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(render(size, rounded), 9))
        + chunk(b"IEND", b"")
    )


def ico(sizes):
    images = [png(s, True) for s in sizes]
    out = bytearray(struct.pack("<HHH", 0, 1, len(images)))
    offset = 6 + 16 * len(images)
    for s, data in zip(sizes, images):
        out += struct.pack("<BBBBHHII", s, s, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    for data in images:
        out += data
    return bytes(out)


OUT.mkdir(parents=True, exist_ok=True)
(OUT / "favicon.ico").write_bytes(ico([16, 32, 48]))
# iOS rounds the corners itself, so the home-screen icon is a full square.
(OUT / "apple-touch-icon.png").write_bytes(png(180, False))
print("wrote", OUT / "favicon.ico", "and", OUT / "apple-touch-icon.png")
