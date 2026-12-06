#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 JPEG).

Built from scratch for the make.fun news-image-20261206 bounty. Every story
was verified against real reporting (see README.md for sources). The image is
drawn with Pillow primitives only: flat illustration panels, no generated or
copied artwork, no network. Deterministic: same input, same bytes.
Run:  python3 draw.py            (writes entry.png next to this file)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28

# Palette: newsprint cream, ink black, signal red, navy, gold.
CREAM = (250, 245, 236)
INK = (25, 25, 25)
RED = (179, 39, 30)
NAVY = (31, 42, 68)
GOLD = (201, 162, 39)
GREY = (110, 108, 100)
CARD = (255, 255, 255)
DARKBAND = (24, 24, 24)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines no wider than max_w, keeping words whole."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def flame(draw, x, y, s, c1, c2):
    """A simple two-tone flame teardrop, base at (x, y), size s."""
    outer = [(x, y), (x - 0.55 * s, y - 0.55 * s), (x - 0.28 * s, y - 1.05 * s),
             (x, y - 1.45 * s), (x + 0.30 * s, y - 1.0 * s),
             (x + 0.55 * s, y - 0.5 * s)]
    draw.polygon(outer, fill=c1)
    inner = [(x, y - 0.05 * s), (x - 0.28 * s, y - 0.45 * s),
             (x - 0.12 * s, y - 0.85 * s), (x, y - 1.05 * s),
             (x + 0.16 * s, y - 0.8 * s), (x + 0.28 * s, y - 0.42 * s)]
    draw.polygon(inner, fill=c2)

# ---- illustration panels (flat, drawn from primitives) --------------------

def scene_fort_hood(d, x, y, w, h):
    """Navy field, white star, red-and-white stripes: the US military."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.polygon(star_points(x + 92, y + h // 2, 52, 21), fill=(255, 255, 255))
    for i, col in enumerate([(255, 255, 255), RED, (255, 255, 255), RED]):
        d.rectangle([x + w - 118 + i * 28, y, x + w - 92 + i * 28, y + h], fill=col)
    d.rectangle([x, y + h - 8, x + w, y + h], fill=GOLD)


def scene_tunnel(d, x, y, w, h):
    """A dark tunnel mouth, flames and smoke, a yellow bus trapped inside."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 34, 34))
    d.pieslice([x + 28, y, x + w - 28, y + 220], 180, 360, fill=(8, 8, 8))
    # smoke drifting out of the mouth
    for cx, cy, r in [(x + 120, y + 26, 22), (x + 170, y + 16, 28),
                      (x + 230, y + 28, 20), (x + 320, y + 20, 24)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 118))
    flame(d, x + 150, y + h - 18, 46, (232, 100, 27), (245, 179, 1))
    flame(d, x + 215, y + h - 18, 58, (232, 100, 27), (245, 179, 1))
    flame(d, x + 285, y + h - 18, 42, (232, 100, 27), (245, 179, 1))
    # the bus, caught behind the fire
    bx, by = x + w - 150, y + h - 62
    d.rounded_rectangle([bx, by, bx + 128, by + 48], radius=8, fill=(242, 194, 0))
    for i in range(4):
        d.rectangle([bx + 12 + i * 30, by + 10, bx + 34 + i * 30, by + 26],
                    fill=(30, 30, 30))
    d.ellipse([bx + 18, by + 40, bx + 34, by + 56], fill=(20, 20, 20))
    d.ellipse([bx + 96, by + 40, bx + 112, by + 56], fill=(20, 20, 20))


def scene_mi6(d, x, y, w, h):
    """The number is the picture: 600,000 dead, 1.6m casualties."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 230, 238))
    f_big = font(SANS_B, 66)
    f_small = font(SANS_B, 19)
    d.text((x + 22, y + 14), "600,000", font=f_big, fill=RED)
    d.text((x + 24, y + 86), "RUSSIAN TROOPS KILLED", font=f_small, fill=INK)
    d.rectangle([x + 24, y + 110, x + w - 24, y + 122], fill=(255, 255, 255))
    d.rectangle([x + 24, y + 110, x + 24 + 300, y + 122], fill=RED)


def scene_mine(d, x, y, w, h):
    """Desert mountains and a mine headframe at Reko Diq, Balochistan."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 217, 176))
    d.ellipse([x + w - 92, y + 14, x + w - 44, y + 62], fill=(240, 180, 60))
    d.polygon([(x, y + h), (x + 130, y + 34), (x + 260, y + h)],
              fill=(178, 138, 84))
    d.polygon([(x + 180, y + h), (x + 330, y + 52), (x + w, y + h)],
              fill=(150, 112, 66))
    # headframe: two legs, cross-brace, sheave wheel
    hx = x + 96
    d.line([hx, y + h, hx + 26, y + 26], fill=(60, 48, 38), width=6)
    d.line([hx + 64, y + h, hx + 38, y + 26], fill=(60, 48, 38), width=6)
    d.line([hx + 8, y + 96, hx + 56, y + 96], fill=(60, 48, 38), width=4)
    d.line([hx + 14, y + 66, hx + 50, y + 66], fill=(60, 48, 38), width=4)
    d.ellipse([hx + 18, y + 12, hx + 46, y + 40], outline=(60, 48, 38), width=4)
    d.line([hx + 32, y + 40, hx + 32, y + h], fill=(60, 48, 38), width=3)

# ---- page layout ------------------------------------------------------------

STORIES = [
    dict(kicker="UNITED STATES · FORT HOOD, TEXAS",
         headline="FORT HOOD SHOOTER EXECUTED",
         sub="Nidal Hasan, who killed 13 in 2009, dies by firing squad — "
             "the first since WWII.",
         source="AP", scene=scene_fort_hood),
    dict(kicker="CHINA · FUJIAN PROVINCE",
         headline="TUNNEL FIRE KILLS 26",
         sub="A truck caught fire in the Jikeng Tunnel; 26 died, most of "
             "them bus passengers behind it.",
         source="CCTV / Xinhua", scene=scene_tunnel),
    dict(kicker="UKRAINE WAR · DOHA FORUM",
         headline="MI6: 600,000 RUSSIAN DEAD",
         sub="MI6 chief Metreweli puts Russian casualties at 1.6m — and "
             "2026 gains at 0.3% of Ukraine.",
         source="AP / CNN", scene=scene_mi6),
    dict(kicker="PAKISTAN · BALOCHISTAN",
         headline="8 HOSTAGES KILLED AT MINE",
         sub="Gunmen stormed Barrick's Reko Diq mine, killing eight "
             "hostages — three of them foreign workers.",
         source="AP / Reuters", scene=scene_mine),
]

ALSO_ON = [
    "Trump names Mike Waltz press secretary",
    "Bolton jailed 6 months over classified files",
    "Bitcoin drops below $41,000",
    "Rain floods Gaza tent camps",
]


def draw_card(d, x, y, w, h, story):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=(200, 196, 186), width=2)
    story["scene"](d, x + 2, y + 2, w - 4, 132)
    tx = x + 18
    d.text((tx, y + 146), story["kicker"], font=font(SANS_B, 16), fill=RED)
    head = wrap(d, story["headline"], font(SANS_B, 24), w - 36)
    hy = y + 172
    for line in head[:2]:
        d.text((tx, hy), line, font=font(SANS_B, 24), fill=INK)
        hy += 30
    sub = wrap(d, story["sub"], font(SANS, 18), w - 36)
    sy = y + 236
    for line in sub[:2]:
        d.text((tx, sy), line, font=font(SANS, 18), fill=(52, 52, 52))
        sy += 23
    src = "Source: " + story["source"]
    d.text((x + w - 18 - d.textlength(src, font=font(SANS, 14)),
            y + h - 24), src, font=font(SANS, 14), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Header: eyebrow, date, rule.
    d.text((MARGIN, 26), "THE WORLD IN ONE DAY",
           font=font(SANS_B, 26), fill=RED)
    d.text((MARGIN, 58), "Sunday, 6 December 2026",
           font=font(SERIF_B, 56), fill=INK)
    d.rectangle([MARGIN, 138, W - MARGIN, 142], fill=INK)
    d.rectangle([MARGIN, 146, W - MARGIN, 148], fill=RED)

    # 2 x 2 story grid.
    cw, ch, gap = 476, 324, 16
    for i, story in enumerate(STORIES):
        cx = MARGIN + (i % 2) * (cw + gap)
        cy = 164 + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, story)

    # ALSO ON strip.
    ay = 164 + 2 * ch + gap + 12
    d.rectangle([MARGIN, ay, W - MARGIN, ay + 96], fill=DARKBAND)
    d.text((MARGIN + 18, ay + 12), "ALSO ON",
           font=font(SANS_B, 18), fill=GOLD)
    for i, item in enumerate(ALSO_ON):
        ix = MARGIN + 18 + (i % 2) * 468
        iy = ay + 40 + (i // 2) * 26
        d.text((ix, iy), "•  " + item, font=font(SANS, 17),
               fill=(235, 235, 235))

    # Footer date line.
    foot = ("Sunday 6 December 2026  ·  Sources: AP, Reuters, CNN, CCTV / Xinhua  ·  "
            "Stories first reported 5–6 Dec 2026")
    fw = d.textlength(foot, font=font(SANS, 15))
    d.text(((W - fw) / 2, ay + 108), foot, font=font(SANS, 15), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "JPEG", quality=90, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
