#!/usr/bin/env python3
"""Generate the 56 Minor Arcana for Tarot Master in PIL.

Same palette as the generated Majors: deep purple ground (#241243),
double gold border, gold suit glyphs drawn from primitives.
Number cards: pip layouts of the suit glyph. Court cards: one large
central glyph, a crown motif above (crown for King/Queen, small circlet
for Page, helmet plume for Knight), small glyphs in two corners.
Rank initial in the top-left corner, DejaVu, gold.
Output: ~/workspace/tarot/webapp/assets/cards/<rank>-of-<suit>.png, 512x768.
"""
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 512, 768
OUT = os.path.expanduser("~/workspace/tarot/webapp/assets/cards")

BG = (36, 18, 67)          # #241243
BG_INNER = (46, 24, 84)
GOLD = (212, 175, 55)
GOLD_LIGHT = (240, 209, 110)
GOLD_DARK = (150, 120, 35)
STAR = (255, 236, 170)

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(FONT_PATH, size)


def star_points(cx, cy, r, rot=-math.pi / 2, inner=0.45):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * inner
        a = rot + i * math.pi / 5
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return pts


def draw_star(d, cx, cy, r, fill=STAR):
    d.polygon(star_points(cx, cy, r), fill=fill)


def base_card():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # subtle starfield
    import random
    random.seed(7)
    for _ in range(90):
        x, y = random.randint(20, W - 20), random.randint(20, H - 20)
        r = random.choice([1, 1, 2])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 70, 140))
    # double gold border
    d.rectangle([10, 10, W - 11, H - 11], outline=GOLD, width=6)
    d.rectangle([26, 26, W - 27, H - 27], outline=GOLD_DARK, width=2)
    d.rectangle([34, 34, W - 35, H - 35], outline=GOLD, width=2)
    # inner field
    d.rectangle([38, 38, W - 39, H - 39], fill=BG_INNER)
    # corner stars on the border
    for cx, cy in [(26, 26), (W - 26, 26), (26, H - 26), (W - 26, H - 26)]:
        draw_star(d, cx, cy, 9)
    return img, d


# ─── Suit glyphs (drawn centered at cx, cy, sized by s = half-height) ───

def glyph_wand(d, cx, cy, s):
    """A sprouting staff: vertical branch with leaves."""
    wdt = max(4, int(s * 0.16))
    d.line([cx, cy + s, cx, cy - s], fill=GOLD, width=wdt)
    d.line([cx, cy + s, cx - s * 0.18, cy + s * 1.12], fill=GOLD, width=wdt)
    d.line([cx, cy + s, cx + s * 0.18, cy + s * 1.12], fill=GOLD, width=wdt)
    # sprout leaves
    for sign, yy in [(-1, -0.45), (1, -0.15), (-1, 0.15)]:
        lx = cx + sign * s * 0.42
        ly = cy + yy * s
        d.polygon([(cx, cy + yy * s + s * 0.18), (lx, ly - s * 0.16),
                   (lx + sign * s * 0.16, ly + s * 0.14)], fill=GOLD_LIGHT)
        d.line([cx, cy + yy * s + s * 0.18, lx, ly], fill=GOLD_LIGHT, width=3)
    draw_star(d, cx, cy - s * 1.05, s * 0.22)


def glyph_cup(d, cx, cy, s):
    """A chalice."""
    # bowl
    d.pieslice([cx - s * 0.75, cy - s * 0.95, cx + s * 0.75, cy + s * 0.35],
               start=0, end=180, fill=GOLD)
    d.rectangle([cx - s * 0.75, cy - s * 0.62, cx + s * 0.75, cy - s * 0.30], fill=GOLD)
    # rim highlight
    d.line([cx - s * 0.75, cy - s * 0.62, cx + s * 0.75, cy - s * 0.62], fill=GOLD_LIGHT, width=4)
    # stem + base
    d.rectangle([cx - s * 0.10, cy + s * 0.28, cx + s * 0.10, cy + s * 0.72], fill=GOLD)
    d.ellipse([cx - s * 0.34, cy + s * 0.52, cx + s * 0.34, cy + s * 0.78], fill=GOLD)
    d.rectangle([cx - s * 0.52, cy + s * 0.72, cx + s * 0.52, cy + s * 0.88], fill=GOLD)
    draw_star(d, cx, cy - s * 0.05, s * 0.20)


def glyph_sword(d, cx, cy, s):
    """An upright sword."""
    # blade
    d.polygon([(cx, cy - s * 1.15), (cx - s * 0.13, cy - s * 0.72),
               (cx - s * 0.13, cy + s * 0.30), (cx + s * 0.13, cy + s * 0.30),
               (cx + s * 0.13, cy - s * 0.72)], fill=GOLD_LIGHT)
    d.line([cx, cy - s * 1.05, cx, cy + s * 0.26], fill=GOLD_DARK, width=3)
    # crossguard
    d.rectangle([cx - s * 0.52, cy + s * 0.30, cx + s * 0.52, cy + s * 0.44], fill=GOLD)
    d.ellipse([cx - s * 0.60, cy + s * 0.28, cx - s * 0.40, cy + s * 0.46], fill=GOLD)
    d.ellipse([cx + s * 0.40, cy + s * 0.28, cx + s * 0.60, cy + s * 0.46], fill=GOLD)
    # grip + pommel
    d.rectangle([cx - s * 0.09, cy + s * 0.44, cx + s * 0.09, cy + s * 0.82], fill=GOLD_DARK)
    d.ellipse([cx - s * 0.17, cy + s * 0.80, cx + s * 0.17, cy + s * 1.08], fill=GOLD)


def glyph_pentacle(d, cx, cy, s):
    """A coin with a star."""
    d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=GOLD)
    d.ellipse([cx - s * 0.82, cy - s * 0.82, cx + s * 0.82, cy + s * 0.82],
              outline=GOLD_DARK, width=4)
    draw_star(d, cx, cy, s * 0.62, fill=(120, 84, 20))


GLYPHS = {"wands": glyph_wand, "cups": glyph_cup,
          "swords": glyph_sword, "pentacles": glyph_pentacle}

# Pip layouts as (col, row) fractions of the field for counts 2..10.
FIELD = (70, 90, W - 70, H - 90)  # x0, y0, x1, y1


def pip_positions(n):
    x0, y0, x1, y1 = FIELD
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lx, rx = x0 + (x1 - x0) * 0.22, x0 + (x1 - x0) * 0.78
    t, m, b = y0 + (y1 - y0) * 0.14, cy, y0 + (y1 - y0) * 0.86
    q1, q3 = y0 + (y1 - y0) * 0.32, y0 + (y1 - y0) * 0.68
    layouts = {
        2: [(cx, t), (cx, b)],
        3: [(cx, t), (cx, m), (cx, b)],
        4: [(lx, t), (rx, t), (lx, b), (rx, b)],
        5: [(lx, t), (rx, t), (cx, m), (lx, b), (rx, b)],
        6: [(lx, t), (rx, t), (lx, m), (rx, m), (lx, b), (rx, b)],
        7: [(lx, t), (rx, t), (cx, q1), (lx, m), (rx, m), (lx, b), (rx, b)],
        8: [(lx, t), (rx, t), (lx, q1), (rx, q1), (lx, q3), (rx, q3), (lx, b), (rx, b)],
        9: [(lx, t), (rx, t), (lx, q1), (rx, q1), (cx, m), (lx, q3), (rx, q3), (lx, b), (rx, b)],
        10: [(lx, t), (rx, t), (cx, q1), (lx, q1), (rx, q1), (lx, q3), (rx, q3), (cx, q3 + 30), (lx, b), (rx, b)],
    }
    return layouts[n]


def rank_label(d, label):
    f = font(44)
    d.text((52, 46), label, font=f, fill=GOLD_LIGHT,
           stroke_width=1, stroke_fill=GOLD_DARK)


def number_card(suit, n, label):
    img, d = base_card()
    g = GLYPHS[suit]
    if n == 1:
        g(d, W / 2, H / 2, 150)
    else:
        size = 62 if n <= 6 else 52
        for (x, y) in pip_positions(n):
            g(d, x, y, size)
    rank_label(d, label)
    return img


def crown(d, cx, cy, s, kind):
    """Crown motif: full crown (king/queen), circlet (page), plume (knight)."""
    if kind in ("king", "queen"):
        band_y = cy + s * 0.35
        pts = [(cx - s, band_y), (cx - s, cy - s * 0.30), (cx - s * 0.5, cy + s * 0.05),
               (cx, cy - s * 0.55), (cx + s * 0.5, cy + s * 0.05),
               (cx + s, cy - s * 0.30), (cx + s, band_y)]
        d.polygon(pts, fill=GOLD)
        d.rectangle([cx - s, band_y, cx + s, band_y + s * 0.22], fill=GOLD_DARK)
        for px in (-0.66, 0, 0.66):
            draw_star(d, cx + px * s, cy - s * 0.42 if px == 0 else cy - s * 0.22, s * 0.16)
        if kind == "queen":
            d.ellipse([cx - s * 0.14, cy - s * 0.95, cx + s * 0.14, cy - s * 0.67], fill=GOLD_LIGHT)
    elif kind == "page":
        d.arc([cx - s * 0.8, cy - s * 0.3, cx + s * 0.8, cy + s * 0.5], start=180, end=360, fill=GOLD, width=8)
        draw_star(d, cx, cy - s * 0.28, s * 0.22)
    else:  # knight — helmet plume: arc of feathers
        for a in range(-70, 75, 24):
            rad = math.radians(a - 90)
            x2 = cx + s * 0.95 * math.cos(rad)
            y2 = cy + s * 0.55 * math.sin(rad)
            d.line([cx, cy, x2, y2], fill=GOLD_LIGHT, width=7)
        d.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16], fill=GOLD)


def court_card(suit, rank):
    img, d = base_card()
    g = GLYPHS[suit]
    cx, cy = W / 2, H / 2 + 40
    crown(d, cx, 215, 62, rank)
    g(d, cx, cy, 140)
    # small glyphs in two corners
    g(d, 96, 128, 30)
    g(d, W - 96, H - 128, 30)
    rank_label(d, {"page": "P", "knight": "Kn", "queen": "Q", "king": "K"}[rank])
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    suits = ["wands", "cups", "swords", "pentacles"]
    # File slugs use the spelled-out rank, matching cardSlug() in the app
    # ("Five of Wands" -> five-of-wands.png). Digit slugs (5-of-wands.png)
    # were the original bug: the app never finds those files.
    words = ["two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    ranks = [("ace", 1, "A")] + [(words[n - 2], n, str(n)) for n in range(2, 11)]
    only = set(sys.argv[1:])  # optional: regenerate just these slugs
    count = 0
    for suit in suits:
        for slug, n, label in ranks:
            name = f"{slug}-of-{suit}"
            if only and name not in only:
                continue
            img = number_card(suit, n, label)
            img.save(os.path.join(OUT, f"{name}.png"))
            count += 1
        for rank in ["page", "knight", "queen", "king"]:
            name = f"{rank}-of-{suit}"
            if only and name not in only:
                continue
            img = court_card(suit, rank)
            img.save(os.path.join(OUT, f"{name}.png"))
            count += 1
    print(f"wrote {count} minor arcana cards to {OUT}")


if __name__ == "__main__":
    main()
