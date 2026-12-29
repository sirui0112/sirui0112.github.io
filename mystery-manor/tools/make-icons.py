#!/usr/bin/env python3
"""生成 PWA 图标，不依赖第三方库：深色底上一个琥珀色放大镜，镜片里一颗红点。

    python3 tools/make-icons.py
"""
import math, os, struct, zlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BG    = (0x16, 0x1A, 0x22)   # --panel
GLASS = (0x2A, 0x30, 0x3C)   # --border
RING  = (0xE0, 0xA6, 0x3B)   # --accent
DOT   = (0xE0, 0x56, 0x3B)   # --danger


def cover(d):
    """到边缘的有向距离 -> 覆盖率 0..1，边缘一个像素内线性过渡。"""
    return min(max(0.5 - d, 0.0), 1.0)


def segment(px, py, ax, ay, bx, by):
    t = ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
    t = min(max(t, 0.0), 1.0)
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


def mix(c, col, a):
    return tuple(int(c[i] + (col[i] - c[i]) * a) for i in range(3))


def render(s):
    rows = []
    for y in range(s):
        row = bytearray()
        for x in range(s):
            px, py = x + 0.5, y + 0.5
            r = math.hypot(px - 0.44 * s, py - 0.44 * s)
            c = mix(BG, RING, cover(segment(px, py, 0.58 * s, 0.58 * s, 0.74 * s, 0.74 * s) - 0.045 * s))
            c = mix(c, RING, cover(r - 0.215 * s))
            c = mix(c, GLASS, cover(r - 0.165 * s))
            c = mix(c, DOT, cover(r - 0.06 * s))
            row += bytes(c)
        rows.append(row)
    return rows


def write_png(path, s, rows):
    raw = b"".join(b"\x00" + bytes(r) for r in rows)
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", s, s, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


for s in (180, 192, 512):
    write_png(os.path.join(HERE, "icon-%d.png" % s), s, render(s))
    print("icon-%d.png" % s)
