#!/usr/bin/env python3
"""Draws entry.png: the world news of Friday 27 November 2026 in one image.

A newspaper front page, drawn in code with Pillow. Every story on it was
reported on 27 November 2026 (see SOURCES.md). All coordinates are fixed
and the only randomness is seeded, so the PNG is byte-for-byte identical
on every run.

Layout (1024x1024): masthead with the date, huge; the US Thanksgiving
storm as the lead; a 2x2 grid (SpaceX's million satellites / Ukraine /
the Strait of Hormuz / North Korea); and a ticker strip with four more
of the day's stories.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 32)
GRAY = (96, 92, 84)
RED = (178, 34, 34)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading=1.18):
    x, y = xy
    lh = int(fnt.size * leading)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def fit_font(draw, text, path, max_size, max_width):
    size = max_size
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_width:
        size -= 2
    return font(path, size)


# ------------------------------------------------------- scenes
# Each scene draws into a box of any size; coordinates are fractions of it.

def _box(d, box, fn):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    fn(d, x0, y0, w, h)


def storm(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(52, 61, 82))
    rng = random.Random(27)
    for _ in range(90):  # snow
        sx = x0 + rng.randint(4, max(5, w - 4))
        sy = y0 + rng.randint(4, max(5, int(h * 0.8)))
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=(235, 240, 248))
    for fx, fy, fr in [(0.22, 0.17, 0.20), (0.52, 0.13, 0.25), (0.82, 0.16, 0.20)]:
        cx, cy, r = x0 + fx * w, y0 + fy * h, fr * w
        d.ellipse([cx - r, cy - r * 0.5, cx + r, cy + r * 0.5], fill=(148, 160, 182))
    px, py = x0 + 0.16 * w, y0 + 0.42 * h  # a grounded plane, crossed out
    s = w / 300
    d.polygon([(px, py), (px + 128 * s, py + 26 * s), (px + 140 * s, py + 46 * s),
               (px + 18 * s, py + 30 * s)], fill=(214, 219, 228))
    d.polygon([(px + 48 * s, py + 10 * s), (px + 82 * s, py - 30 * s),
               (px + 102 * s, py - 26 * s), (px + 78 * s, py + 18 * s)], fill=(190, 197, 209))
    lw = max(5, int(9 * s))
    d.line([px + 168 * s, py - 14 * s, px + 210 * s, py + 32 * s], fill=RED, width=lw)
    d.line([px + 168 * s, py + 32 * s, px + 210 * s, py - 14 * s], fill=RED, width=lw)
    base = y0 + h
    for i, fx in enumerate([0.06, 0.38, 0.70]):  # houses, one window lit
        hx, hw = x0 + fx * w, 0.24 * w
        d.polygon([(hx, base - 0.13 * h), (hx + hw / 2, base - 0.21 * h), (hx + hw, base - 0.13 * h)],
                  fill=(24, 27, 38))
        d.rectangle([hx + 0.02 * w, base - 0.13 * h, hx + hw - 0.02 * w, base], fill=(24, 27, 38))
        win = (255, 196, 86) if i == 1 else (90, 99, 120)
        d.rectangle([hx + hw * 0.38, base - 0.085 * h, hx + hw * 0.62, base - 0.03 * h], fill=win)


def space(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(16, 22, 52))
    rng = random.Random(11)
    for _ in range(50):  # stars
        sx = x0 + rng.randint(4, max(5, w - 4))
        sy = y0 + rng.randint(4, max(5, h - 4))
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(220, 226, 245))
    cx, cy = x0 + w / 2, y0 + h / 2
    s = min(w, h) / 300
    for fx, fy in [(-0.36, -0.30), (0.36, -0.30), (-0.36, 0.32), (0.36, 0.32), (0, -0.38)]:
        sx, sy = cx + fx * w, cy + fy * h
        d.rectangle([sx - 13 * s, sy - 9 * s, sx + 13 * s, sy + 9 * s], fill=(196, 205, 224))
        d.rectangle([sx - 36 * s, sy - 6 * s, sx - 16 * s, sy + 6 * s], fill=(96, 130, 200))
        d.rectangle([sx + 16 * s, sy - 6 * s, sx + 36 * s, sy + 6 * s], fill=(96, 130, 200))
    d.polygon([(cx, cy - 80 * s), (cx + 19 * s, cy - 22 * s), (cx - 19 * s, cy - 22 * s)],
              fill=(238, 240, 246))
    d.rectangle([cx - 19 * s, cy - 22 * s, cx + 19 * s, cy + 46 * s], fill=(238, 240, 246))
    d.ellipse([cx - 8 * s, cy - 40 * s, cx + 8 * s, cy - 24 * s], fill=(96, 130, 200))
    d.polygon([(cx - 19 * s, cy + 24 * s), (cx - 38 * s, cy + 54 * s), (cx - 19 * s, cy + 54 * s)],
              fill=(200, 44, 44))
    d.polygon([(cx + 19 * s, cy + 24 * s), (cx + 38 * s, cy + 54 * s), (cx + 19 * s, cy + 54 * s)],
              fill=(200, 44, 44))
    d.polygon([(cx - 10 * s, cy + 46 * s), (cx + 10 * s, cy + 46 * s), (cx, cy + 80 * s)],
              fill=(255, 166, 66))


def ukraine(d, x0, y0, w, h):
    mid = y0 + h / 2
    d.rectangle([x0, y0, x0 + w, mid], fill=(38, 92, 164))
    d.rectangle([x0, mid, x0 + w, y0 + h], fill=(240, 199, 60))
    cx, cy = x0 + w / 2, mid
    s = min(w, h) / 300
    d.ellipse([cx - 60 * s, cy - 22 * s, cx + 38 * s, cy + 24 * s], fill=WHITE)
    d.ellipse([cx + 28 * s, cy - 38 * s, cx + 62 * s, cy - 8 * s], fill=WHITE)
    d.polygon([(cx + 60 * s, cy - 26 * s), (cx + 78 * s, cy - 19 * s), (cx + 60 * s, cy - 12 * s)],
              fill=(240, 160, 60))
    d.polygon([(cx - 34 * s, cy - 14 * s), (cx - 86 * s, cy - 50 * s), (cx - 72 * s, cy - 2 * s),
               (cx - 98 * s, cy + 8 * s), (cx - 38 * s, cy + 12 * s)], fill=(232, 236, 242))
    d.polygon([(cx - 58 * s, cy + 10 * s), (cx - 100 * s, cy + 24 * s), (cx - 56 * s, cy + 26 * s)],
              fill=(232, 236, 242))
    d.ellipse([cx + 42 * s, cy - 28 * s, cx + 49 * s, cy - 21 * s], fill=INK)


def hormuz(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(196, 222, 235))
    r = 0.11 * w
    d.ellipse([x0 + w - r - 10, y0 + 12, x0 + w - 10, y0 + 12 + 2 * r], fill=(255, 176, 66))
    sea = y0 + 0.58 * h
    d.rectangle([x0, sea, x0 + w, y0 + h], fill=(30, 96, 140))
    for row in range(3):
        yy = sea + 12 + row * 0.11 * h
        for wx in range(int(x0 + 6), int(x0 + w - 34), 44):
            d.arc([wx, yy, wx + 30, yy + 12], 180, 360, fill=(170, 214, 235), width=3)
    s = w / 300
    hx, hy = x0 + 0.08 * w, sea - 36 * s
    d.polygon([(hx, hy), (hx + 252 * s, hy), (hx + 226 * s, hy + 32 * s), (hx + 22 * s, hy + 32 * s)],
              fill=(38, 42, 52))
    d.rectangle([hx + 26 * s, hy - 15 * s, hx + 198 * s, hy], fill=(150, 58, 44))
    d.rectangle([hx + 198 * s, hy - 38 * s, hx + 228 * s, hy], fill=(238, 240, 246))
    d.rectangle([hx + 207 * s, hy - 29 * s, hx + 220 * s, hy - 17 * s], fill=(38, 92, 164))


def korea(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(30, 30, 36))
    s = min(w, h) / 300
    cx, cy = x0 + 0.26 * w, y0 + 0.20 * h  # red star
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = (34 if i % 2 == 0 else 15) * s
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(200, 44, 44))
    mx, my = x0 + 0.34 * w, y0 + 0.78 * h  # missile climbing from its flame
    d.polygon([(mx, my), (mx + 84 * s, my - 100 * s), (mx + 104 * s, my - 78 * s),
               (mx + 22 * s, my + 18 * s)], fill=(226, 230, 238))
    d.polygon([(mx + 84 * s, my - 100 * s), (mx + 110 * s, my - 122 * s), (mx + 104 * s, my - 78 * s)],
              fill=(200, 44, 44))
    d.polygon([(mx + 2 * s, my + 2 * s), (mx - 24 * s, my + 30 * s), (mx + 16 * s, my + 16 * s)],
              fill=(255, 166, 66))
    d.polygon([(mx + 18 * s, my + 14 * s), (mx + 4 * s, my + 42 * s), (mx + 30 * s, my + 20 * s)],
              fill=(255, 120, 50))


SCENES = {"storm": storm, "space": space, "ukraine": ukraine,
          "hormuz": hormuz, "korea": korea}


def panel(img, box, scene, kicker, headline, sub, head_size, tile_w):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    d.rectangle(box, outline=INK, width=2)
    _box(d, (x0 + 8, y0 + 8, x0 + 8 + tile_w, y1 - 8), SCENES[scene])
    d = ImageDraw.Draw(img)
    tx = x0 + 8 + tile_w + 14
    tw = x1 - tx - 12
    y = y0 + 12
    d.text((tx, y), kicker, font=font(SANS_B, 19), fill=RED)
    y += 28
    y = text_block(d, (tx, y), headline, font(SERIF_B, head_size), INK, tw, 1.12)
    y += 5
    text_block(d, (tx, y), sub, font(SANS, 19 if head_size < 40 else 22),
               (52, 50, 46), tw, 1.22)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    centered(d, W // 2, 22, "T H E   D A Y   I N   O N E   P I C T U R E", font(SANS_B, 25), GRAY)
    date_f = fit_font(d, "FRIDAY 27 NOVEMBER 2026", SERIF_B, 64, 950)
    centered(d, W // 2, 56, "FRIDAY 27 NOVEMBER 2026", date_f, INK)
    d.line([36, 140, W - 36, 140], fill=INK, width=5)
    d.line([36, 150, W - 36, 150], fill=INK, width=2)

    panel(img, (28, 166, 996, 446), "storm", "UNITED STATES — THANKSGIVING DAY",
          "STORM GROUNDS THANKSGIVING",
          "Nearly 400 flights cancelled and 724,000 homes left without power "
          "by a holiday storm — and New York's Thanksgiving parade postponed "
          "for the first time in 100 years.", 42, 264)

    panel(img, (28, 462, 506, 678), "space", "SPACE",
          "A MILLION SATELLITES",
          "SpaceX cleared to put data centres in orbit; Musk pledges "
          "shares to every US child.", 26, 118)
    panel(img, (518, 462, 996, 678), "ukraine", "UKRAINE",
          "STRIKES — AND THE DEAD EXCHANGED",
          "Russian strikes kill five, cut power; Kyiv and Moscow swap "
          "their dead.", 26, 118)
    panel(img, (28, 694, 506, 910), "hormuz", "STRAIT OF HORMUZ",
          "TANKERS ROCKED IN HORMUZ",
          "Explosions reported on three tankers in the strait; oil "
          "climbs on supply fears.", 26, 118)
    panel(img, (518, 694, 996, 910), "korea", "NORTH KOREA",
          "KIM ORDERS MORE NUKES",
          "North Korea's Kim expands the nuclear programme despite "
          "Washington's overture.", 26, 118)

    d = ImageDraw.Draw(img)
    d.rectangle([28, 926, 996, 1006], fill=INK)
    text_block(d, (46, 936),
               "ALSO TODAY — Bangkok oil-depot blast injures seven · World "
               "chess title: game three drawn · EU leaders tap de Cos to "
               "head the ECB · India–NZ Test opens in Christchurch",
               font(SANS_B, 19), WHITE, 924, 1.22)

    out = Path(__file__).with_name("entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
