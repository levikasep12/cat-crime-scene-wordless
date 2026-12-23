#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Renders one square, wordless illustration: a grey cat sitting proudly
beside an overturned flowerpot, spilled soil, and a trail of paw
prints leading straight to the suspect. No caption, no lettering.
Pure standard library, deterministic, independent of the caller's
working directory.
"""

import math
import struct
import zlib
from pathlib import Path

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        for x in range(int(cx - rx), int(cx + rx) + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def triangle(a, b, c, rgb):
    (x0, y0), (x1, y1), (x2, y2) = a, b, c
    for y in range(min(y0, y1, y2), max(y0, y1, y2) + 1):
        for x in range(min(x0, x1, x2), max(x0, x1, x2) + 1):
            d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if d == 0:
                continue
            u = ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d
            v = ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d
            if u >= 0 and v >= 0 and u + v <= 1:
                put(x, y, rgb)


def thick_line(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, width, width, rgb)


def paw(cx, cy, scale, rgb):
    ellipse(cx, cy, 24 * scale, 18 * scale, rgb)
    for dx in (-27, -9, 9, 27):
        ellipse(cx + dx * scale, cy - 28 * scale, 9 * scale, 12 * scale, rgb)


def draw():
    # Cool mint wall, a window of daylight, pale floorboards.
    for y in range(H):
        t = y / H
        rect(0, y, W, y + 1, (int(214 - 26 * t), int(232 - 24 * t), int(220 - 20 * t)))
    rect(640, 90, 950, 430, (248, 244, 214))    # window light
    rect(640, 90, 950, 430, (248, 244, 214))
    for x in range(640, 951, 10):
        rect(x, 90, x + 3, 430, (238, 232, 196))
    rect(784, 90, 806, 430, (196, 206, 188))    # window frame
    rect(640, 248, 950, 270, (196, 206, 188))
    rect(0, 716, W, H, (206, 178, 140))         # floor
    for x in range(0, W, 128):
        rect(x, 716, x + 4, H, (188, 158, 118))
    ellipse(500, 790, 450, 58, (192, 162, 122))

    # Spilled soil fan spreading from the fallen pot.
    soil = (96, 66, 42)
    ellipse(690, 828, 250, 54, soil)
    ellipse(540, 862, 150, 36, (110, 78, 50))
    for cx, cy, r in ((452, 820, 18), (884, 796, 15), (620, 896, 12), (790, 884, 10)):
        ellipse(cx, cy, r, r // 2 + 3, soil)

    # Overturned terracotta pot on its side, rim toward the soil.
    terra = (196, 96, 62)
    triangle((700, 640), (700, 820), (884, 782), terra)
    triangle((700, 640), (884, 782), (884, 690), (210, 110, 72))
    ellipse(700, 730, 40, 92, (172, 78, 48))    # pot base
    ellipse(884, 736, 34, 58, (150, 64, 40))    # rim
    ellipse(886, 736, 22, 42, soil)             # soil at the mouth
    thick_line(724, 668, 856, 706, 10, (222, 128, 88))  # glaze band

    # The plant, escaped: bent stem and leaves sprawled on the floor.
    green = (74, 148, 84)
    thick_line(880, 730, 800, 640, 9, (58, 122, 66))
    thick_line(880, 730, 940, 660, 9, (58, 122, 66))
    for cx, cy, rx, ry in ((786, 622, 58, 26), (838, 586, 52, 24),
                            (948, 640, 54, 25), (912, 580, 46, 22),
                            (760, 680, 44, 20)):
        ellipse(cx, cy, rx, ry, green)
        thick_line(cx - rx + 8, cy, cx + rx - 8, cy, 4, (52, 110, 60))
    ellipse(856, 548, 26, 26, (232, 120, 140))  # one surviving flower
    ellipse(856, 548, 11, 11, (250, 206, 92))

    # The suspect: grey cat, chest out, sitting very proudly.
    grey = (128, 134, 148)
    light = (226, 230, 238)
    dark = (96, 102, 118)
    thick_line(150, 820, 262, 866, 28, grey)    # tail wrapped round
    thick_line(262, 866, 392, 862, 28, grey)
    ellipse(330, 656, 160, 190, grey)           # body
    ellipse(330, 706, 98, 136, light)           # chest
    ellipse(262, 844, 58, 28, grey)             # paws, one soil-dusted
    ellipse(398, 844, 58, 28, grey)
    ellipse(398, 848, 38, 18, soil)
    triangle((228, 338), (262, 198), (328, 300), grey)   # ears
    triangle((432, 338), (398, 198), (332, 300), grey)
    triangle((248, 314), (268, 234), (308, 296), (240, 178, 178))
    triangle((412, 314), (392, 234), (352, 296), (240, 178, 178))
    ellipse(330, 400, 152, 132, grey)           # head
    ellipse(330, 458, 88, 62, light)            # muzzle
    for sx in (288, 330, 372):                 # tabby stripes
        thick_line(sx, 282, sx, 324, 9, dark)
    for ex in (272, 388):                      # huge innocent eyes
        ellipse(ex, 400, 40, 46, (255, 252, 244))
        ellipse(ex, 404, 23, 29, (196, 140, 52))
        ellipse(ex, 404, 10, 21, (24, 24, 24))
        ellipse(ex - 8, 388, 7, 7, (255, 255, 255))
    triangle((315, 452), (345, 452), (330, 470), (214, 110, 116))
    thick_line(330, 470, 330, 486, 5, (110, 84, 84))
    thick_line(330, 486, 308, 498, 5, (110, 84, 84))
    thick_line(330, 486, 352, 498, 5, (110, 84, 84))
    for wy in (454, 474, 494):                 # whiskers
        thick_line(240, wy, 128, wy - 12, 4, (250, 250, 246))
        thick_line(420, wy, 532, wy - 12, 4, (250, 250, 246))

    # The evidence trail: soil paw prints from pot to cat.
    paw(612, 884, 0.9, soil)
    paw(522, 908, 0.85, soil)
    paw(436, 888, 0.8, soil)


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main() -> None:
    draw()
    data = png_bytes()
    for out in (
        Path("/output/entry.png"),
        Path(__file__).resolve().parent / "output" / "entry.png",
    ):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
        except OSError:
            continue
    print(f"cat crime scene: {W}x{H}, {len(data)} bytes")


if __name__ == "__main__":
    main()
