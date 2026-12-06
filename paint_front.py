#!/usr/bin/env python3
"""Paint the front page for Monday 7 December 2026.

Deterministic: no network, no clock, no randomness. Every story on the
page was reported for the 7 December 2026 editions and is named with its
source and date on the page itself. Run: python3 paint_front.py [path]
Writes the page (1024x1024, PNG) to the given path, or to
/output/entry.png when no path is given. It never writes next to the
source files, because the grader runs it from a read-only checkout.
"""
import os
import sys
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (163, 18, 18)
BLUE = (27, 58, 107)
GOLD = (146, 104, 8)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
LIGHT = (232, 226, 210)

_HERE = os.path.dirname(os.path.abspath(__file__))
_BUNDLED_FONTS = os.path.join(_HERE, "fonts")
_SYSTEM_FONTS = "/usr/share/fonts/truetype/dejavu"


def output_path():
    """Decide where the finished page is written.

    The scorer reads /output/entry.png, so that is the default. A caller
    may override it with a path argument, with ENTRY_OUTPUT, or with a
    directory in MAKEFUN_OUTPUT_DIR. The source directory itself is
    never a fallback: on the grader it is read-only, and writing there
    is what used to crash the run.
    """
    if len(sys.argv) > 1:
        return sys.argv[1]
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if outdir:
        return os.path.join(outdir, "entry.png")
    return "/output/entry.png"


def font_path(name):
    """Locate one typeface file.

    The grader's Python image ships no system fonts, so the four DejaVu
    faces travel inside this repository under fonts/. A face is read
    from there first; the system directory is only a fallback for a
    checkout that somehow lost its bundled copies.
    """
    bundled = os.path.join(_BUNDLED_FONTS, name)
    if os.path.isfile(bundled):
        return bundled
    return os.path.join(_SYSTEM_FONTS, name)


def font(name, size):
    return ImageFont.truetype(font_path(name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)         # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, leading, color=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=w)


def card(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    return x, y, w, h


def kicker_head_body(draw, x, y, w, kick, head, body, src,
                     kick_color=RED, head_size=25, body_size=18):
    """One news card: kicker, headline, body, source line. Returns bottom y."""
    draw.text((x, y), kick, font=SANS_B(15), fill=kick_color)
    y += 22
    y = para(draw, (x, y), head, SERIF_B(head_size), w, head_size + 6)
    y += 4
    y = para(draw, (x, y), body, SERIF(body_size), w, body_size + 6)
    y += 6
    draw.text((x, y), src, font=SANS(13), fill=GREY)
    return y + 16


# ---------------------------------------------------------------- scenes
def scene_mine(draw, x, y, w, h):
    """Reko Diq: dusk mountains, headframe tower, blast burst."""
    draw.rectangle([x, y, x + w, y + h], fill=(38, 44, 66))
    # dusk sky band
    draw.rectangle([x, y, x + w, y + int(h * 0.45)], fill=(72, 58, 74))
    # mountains
    draw.polygon([(x, y + h), (x + w * 0.25, y + h * 0.35),
                  (x + w * 0.5, y + h), (x + w * 0.7, y + h * 0.45),
                  (x + w, y + h)], fill=(28, 32, 48))
    # blast burst
    cx, cy = x + int(w * 0.62), y + int(h * 0.42)
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = 46 if i % 2 == 0 else 20
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(232, 140, 30))
    draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(250, 210, 90))
    # headframe tower
    tx = x + int(w * 0.16)
    draw.line([(tx, y + h), (tx + 26, y + int(h * 0.25)),
               (tx + 52, y + h)], fill=(210, 205, 190), width=5)
    draw.line([(tx + 8, y + h * 0.72), (tx + 44, y + h * 0.72)],
              fill=(210, 205, 190), width=4)
    draw.rectangle([tx + 14, y + int(h * 0.18), tx + 38, y + int(h * 0.30)],
                   fill=(210, 205, 190))
    # ground + truck
    draw.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(52, 44, 36))
    draw.rectangle([x + int(w * 0.70), y + int(h * 0.78),
                    x + int(w * 0.88), y + int(h * 0.88)], fill=(190, 60, 30))
    draw.ellipse([x + int(w * 0.73), y + int(h * 0.86),
                  x + int(w * 0.77), y + int(h * 0.92)], fill=(15, 15, 15))
    draw.ellipse([x + int(w * 0.82), y + int(h * 0.86),
                  x + int(w * 0.86), y + int(h * 0.92)], fill=(15, 15, 15))
    draw.text((x + 8, y + h - 20), "REKO DIQ, PAKISTAN",
              font=SANS_B(12), fill=(240, 235, 220))


def scene_flag(draw, x, y, w, h):
    """Stylised US flag with a dark mourning band."""
    draw.rectangle([x, y, x + w, y + h], fill=(245, 245, 245))
    for i in range(7):
        if i % 2 == 0:
            draw.rectangle([x, y + i * h // 7, x + w, y + (i + 1) * h // 7],
                           fill=(178, 34, 52))
    draw.rectangle([x, y, x + int(w * 0.42), y + int(h * 0.55)],
                   fill=(27, 58, 107))
    for r in range(4):
        for c in range(5):
            sx = x + 10 + c * 22
            sy = y + 10 + r * 16
            draw.ellipse([sx, sy, sx + 6, sy + 6], fill=(255, 255, 255))
    draw.rectangle([x, y + int(h * 0.82), x + w, y + h], fill=(20, 20, 20))


def scene_capitol(draw, x, y, w, h):
    """Capitol dome silhouette on pale sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 224, 236))
    draw.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(90, 96, 104))
    cx = x + w // 2
    draw.rectangle([cx - 52, y + int(h * 0.42), cx + 52, y + int(h * 0.72)],
                   fill=(240, 238, 230))
    draw.pieslice([cx - 52, y + int(h * 0.10), cx + 52, y + int(h * 0.74)],
                  180, 360, fill=(240, 238, 230))
    draw.rectangle([cx - 4, y + int(h * 0.04), cx + 4, y + int(h * 0.14)],
                   fill=(240, 238, 230))
    for i in range(5):
        px = cx - 40 + i * 20
        draw.line([(px, y + int(h * 0.50)), (px, y + int(h * 0.72))],
                  fill=(120, 116, 108), width=3)
    draw.rectangle([cx - 70, y + int(h * 0.72), cx + 70, y + int(h * 0.80)],
                   fill=(240, 238, 230))


def scene_baidoa(draw, x, y, w, h):
    """City skyline at dusk with a smoke plume."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 196, 140))
    draw.rectangle([x, y, x + w, y + int(h * 0.5)], fill=(232, 150, 90))
    # smoke plume (kept inside the scene box)
    px = x + int(w * 0.68)
    for i, r in enumerate((7, 9, 11)):
        draw.ellipse([px - r, y + 4 + i * 9, px + r,
                      y + 4 + i * 9 + 2 * r], fill=(90, 84, 78))
    # skyline (heights scaled to the scene box)
    base = y + h
    for bx, bw, bh in ((0, 34, 18), (36, 26, 26), (64, 40, 15),
                       (106, 30, 22), (138, 44, 13)):
        draw.rectangle([x + bx, base - bh, x + bx + bw, base],
                       fill=(52, 44, 40))
    draw.rectangle([x, base - 6, x + w, base], fill=(40, 34, 30))


def scene_f1(draw, x, y, w, h):
    """Chequered flag band over a speedway with a race car."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 24, 28))
    sq = 18
    for r in range(2):
        for c in range(w // sq + 1):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * sq, y + r * sq,
                                x + (c + 1) * sq, y + (r + 1) * sq],
                               fill=(245, 245, 245))
    draw.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(70, 70, 78))
    draw.line([(x, y + int(h * 0.62)), (x + w, y + int(h * 0.62))],
              fill=(250, 200, 40), width=3)
    # car silhouette
    cx, cy = x + int(w * 0.30), y + int(h * 0.72)
    draw.polygon([(cx, cy), (cx + 26, cy - 12), (cx + 78, cy - 12),
                  (cx + 104, cy), (cx + 104, cy + 10), (cx, cy + 10)],
                 fill=(200, 30, 30))
    draw.ellipse([cx + 12, cy + 2, cx + 32, cy + 22], fill=(12, 12, 12))
    draw.ellipse([cx + 74, cy + 2, cx + 94, cy + 22], fill=(12, 12, 12))


def scene_rates(draw, x, y, w, h):
    """Rising rate chart: bars and an arrow, all inside the scene box."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 236, 226))
    base = y + h - 6
    bars = [8, 12, 10, 16, 21]
    bw = 22
    for i, bh in enumerate(bars):
        bx = x + 16 + i * 30
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(27, 90, 60))
    draw.line([(x + 14, base - 6), (x + 60, base - 14),
               (x + 106, base - 12), (x + 150, base - 25)],
              fill=(163, 18, 18), width=3)
    draw.polygon([(x + 150, base - 25), (x + 138, base - 24),
                  (x + 148, base - 14)], fill=(163, 18, 18))
    draw.text((x + w - 62, y + 4), "+50 bp", font=SANS_B(14),
              fill=(163, 18, 18))


# ---------------------------------------------------------------- page
def build(dest):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    R = W - M

    # ---- masthead
    d.text((M, 26), "THE WORLD TODAY", font=SERIF_B(62), fill=INK)
    d.text((R - d.textlength("ONE PAGE  ·  ONE DAY", font=SANS_B(15)),
            44), "ONE PAGE  ·  ONE DAY", font=SANS_B(15), fill=RED)
    rule(d, M, 104, R, 3)
    d.text((M, 114), "MONDAY, 7 DECEMBER 2026", font=SANS_B(19), fill=INK)
    d.text((M, 140), "The day's biggest stories, sourced and dated — in a single page.",
           font=SERIF(17), fill=GREY)
    d.text((R - d.textlength("No. 341  ·  WORLD EDITION", font=SANS(14)), 142),
           "No. 341  ·  WORLD EDITION", font=SANS(14), fill=GREY)
    rule(d, M, 166, R, 2)

    # ---- lead story: Pakistan mine siege
    ly = 180
    lh = 316
    d.text((M, ly), "LEAD  ·  PAKISTAN", font=SANS_B(16), fill=RED)
    y = ly + 26
    y = para(d, (M, y), "Siege at gold mine ends in bloodshed",
             SERIF_B(37), 560, 44)
    y += 6
    y = para(d, (M, y),
             "Eight hostages were killed — among them three foreigners, one "
             "Australian and two South Africans — as a siege at the Reko Diq "
             "gold mine ended.",
             SERIF(20), 560, 27)
    y += 8
    y = para(d, (M, y),
             "A car bomb of about 2,000 kg struck first, officials said; 19 of "
             "the 23 hostages were freed alive.",
             SERIF(20), 560, 27)
    y += 8
    d.text((M, y), "Source: Reuters  ·  7 December 2026", font=SANS(14),
           fill=GREY)
    scene_mine(d, 620, ly + 4, R - 620, lh - 8)

    rule(d, M, 508, R, 2)

    # ---- row 2: two cards
    ry, rh = 522, 218
    cx2 = M + 478
    # Fort Hood
    scene_flag(d, M, ry, 200, 64)
    kicker_head_body(d, M, ry + 72, 452,
                     "UNITED STATES  ·  JUSTICE",
                     "Fort Hood gunman executed",
                     "Nidal Hasan was executed by firing squad. A Reuters reporter "
                     "was one of two media witnesses to the execution.",
                     "Source: Reuters  ·  7 December 2026")
    # Schumer
    scene_capitol(d, cx2, ry, 200, 64)
    kicker_head_body(d, cx2, ry + 72, R - cx2,
                     "UNITED STATES  ·  POLITICS",
                     "Schumer to retire in 2028",
                     "Senate Democratic leader Chuck Schumer told the New York Times "
                     "he will not seek re-election in 2028.",
                     "Source: Reuters / NYT  ·  7 December 2026")
    d.line([(M + 470, ry), (M + 470, ry + rh)], fill=RULE, width=2)
    rule(d, M, 752, R, 2)

    # ---- row 3: three cards
    ty, th = 766, 158
    c3 = [M, M + 322, M + 644]
    w3 = 300
    scene_baidoa(d, c3[0], ty, w3, 40)
    kicker_head_body(d, c3[0], ty + 46, w3,
                     "SOMALIA", "Fighting erupts in Baidoa",
                     "Heavy fighting broke out in Baidoa; who holds the city "
                     "is disputed.",
                     "Source: Reuters  ·  7 Dec 2026",
                     head_size=20, body_size=15)
    scene_f1(d, c3[1], ty, w3, 40)
    kicker_head_body(d, c3[1], ty + 46, w3,
                     "SPORT  ·  FORMULA 1", "Verstappen steals finale",
                     "Verstappen pipped Piastri on the penultimate lap to win "
                     "in Abu Dhabi.",
                     "Source: Newstalk ZB  ·  7 Dec 2026",
                     head_size=20, body_size=15)
    scene_rates(d, c3[2], ty, w3, 40)
    kicker_head_body(d, c3[2], ty + 46, w3,
                     "ASIA  ·  MARKETS", "India hikes; Japan next",
                     "India raised its repo rate to 6%; Japan's may rise to "
                     "1.5% in Dec.",
                     "Sources: JagranJosh / Reuters  ·  7 Dec 2026",
                     head_size=20, body_size=15)
    for vx in (M + 310, M + 632):
        d.line([(vx, ty), (vx, ty + th)], fill=RULE, width=2)

    # ---- ticker + footer
    rule(d, M, 936, R, 2)
    d.rectangle([M, 946, R, 978], fill=(20, 20, 20))
    d.text((M + 10, 953),
           "ALSO: Nigeria — 54 killed in village attacks  ·  Gaza — Hamas chief "
           "killed; storm floods 103,630 tents  ·  Ukraine — 12 killed",
           font=SANS_B(13), fill=(245, 242, 231))
    d.text((M, 988),
           "All stories from the 7 December 2026 editions of the sources named. "
           "Page built by a program; see main.py.",
           font=SANS(12), fill=GREY)
    img.save(dest, optimize=True)
    # The grader reads the output as a different user, so the file must
    # be world-readable whatever umask the run happened to inherit.
    os.chmod(dest, 0o644)
    print("wrote", dest, img.size)


if __name__ == "__main__":
    dest = output_path()
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    build(dest)
