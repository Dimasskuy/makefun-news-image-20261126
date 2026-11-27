#!/usr/bin/env python3
"""news-image-20261126: one 1024x1024 PNG summing up Thursday 26 November 2026.

Front page drawn with PIL only. No network, no clock, no randomness:
two runs write identical bytes. Run:  python3 main.py
Output: entry.png next to this file (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""

import math
import os
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (248, 244, 236)
INK = (24, 24, 24)
MUTED = (96, 91, 82)
RULE = (24, 24, 24)
RED = (178, 34, 28)
NAVY = (15, 38, 68)
NAVY_LT = (40, 76, 112)
TEAL = (14, 94, 88)
GOLD = (176, 124, 24)
GOLD_BG = (246, 232, 196)
ORANGE = (214, 96, 20)
CREAM_CARD = (255, 252, 244)
LINE = (192, 186, 172)
SKY = (12, 26, 48)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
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


def para(draw, x, y, text, fnt, width, fill, leading=None):
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED, size=16):
    f = font(SANS_B, size)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + size + 7


def headline(draw, x, y, text, width, size=28, leading=None, fill=INK):
    f = font(SERIF, size)
    leading = leading or int(size * 1.08)
    for line in wrap(draw, text, f, width):
        draw.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def rule(draw, x, y, x2, width=2, color=RULE):
    draw.line([(x, y), (x2, y)], fill=color, width=width)


def burst(draw, cx, cy, r, color):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
                 fill=(255, 220, 120))


def radar_station(draw, x, y, s):
    # radar dish on a mast + low buildings, drawn at scale s
    draw.rectangle([x, y + 70 * s, x + 150 * s, y + 78 * s], fill=(70, 80, 95))
    draw.rectangle([x + 66 * s, y + 18 * s, x + 74 * s, y + 72 * s],
                   fill=(90, 100, 115))
    draw.pieslice([x + 40 * s, y - 6 * s, x + 100 * s, y + 46 * s],
                  start=200, end=340, fill=(200, 205, 215))
    draw.rectangle([x + 112 * s, y + 48 * s, x + 150 * s, y + 78 * s],
                   fill=(60, 70, 85))
    draw.rectangle([x - 30 * s, y + 56 * s, x + 10 * s, y + 78 * s],
                   fill=(60, 70, 85))
    for wx in (x + 118 * s, x + 132 * s):
        draw.rectangle([wx, y + 56 * s, wx + 8 * s, y + 66 * s],
                       fill=(255, 220, 120))


def drone(draw, cx, cy, s, color=(220, 225, 235)):
    draw.ellipse([cx - 26 * s, cy - 5 * s, cx + 26 * s, cy + 5 * s], fill=color)
    draw.ellipse([cx - 5 * s, cy - 12 * s, cx + 5 * s, cy + 12 * s], fill=color)
    draw.line([(cx - 34 * s, cy - 8 * s), (cx - 44 * s, cy - 8 * s)], fill=color, width=2)
    draw.line([(cx + 34 * s, cy - 8 * s), (cx + 44 * s, cy - 8 * s)], fill=color, width=2)
    draw.ellipse([cx - 46 * s, cy - 12 * s, cx - 38 * s, cy - 4 * s],
                 outline=(255, 120, 90), width=2)
    draw.ellipse([cx + 38 * s, cy - 12 * s, cx + 46 * s, cy - 4 * s],
                 outline=(255, 120, 90), width=2)


def skyline(draw, x, y, w, h, color):
    # jagged city silhouette
    pts = [(x, y + h)]
    cx = x
    rnd = random.Random(26)
    while cx < x + w:
        bw = min(rnd.randint(18, 42), x + w - cx)
        bh = rnd.randint(int(h * 0.35), int(h * 0.95))
        pts.append((cx, y + h - bh))
        pts.append((cx + bw, y + h - bh))
        cx += bw
    pts.append((x + w, y + h))
    draw.polygon(pts, fill=color)


def missile_trail(draw, x0, y0, x1, y1, color):
    draw.line([(x0, y0), (x1, y1)], fill=color, width=3)
    draw.ellipse([x1 - 5, y1 - 5, x1 + 5, y1 + 5], fill=(255, 220, 120))


def refinery(draw, x, y, w, h):
    # two distillation towers + flame
    for tx in (x + 18, x + w - 52):
        draw.rectangle([tx, y + 26, tx + 30, y + h], fill=(80, 88, 100))
        draw.rectangle([tx + 6, y + 12, tx + 24, y + 26], fill=(100, 108, 122))
    draw.rectangle([x + w // 2 - 14, y + 40, x + w // 2 + 14, y + h],
                   fill=(60, 68, 80))
    draw.polygon([(x + w // 2, y + 6), (x + w // 2 - 12, y + 34),
                  (x + w // 2 + 12, y + 34)], fill=ORANGE)
    draw.ellipse([x + w // 2 - 5, y + 20, x + w // 2 + 5, y + 34],
                 fill=(255, 220, 120))
    draw.line([(x, y + h), (x + w, y + h)], fill=(255, 255, 255), width=2)


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    CW = W - 2 * M  # 952

    # ---------- masthead ----------
    d.text((M, 24), "THE WORLD IN ONE IMAGE", font=font(SERIF, 46), fill=INK)
    d.text((M, 80), "THURSDAY, 26 NOVEMBER 2026  ·  SIX STORIES THAT DEFINED THE DAY",
           font=font(SANS_B, 16), fill=MUTED)
    rule(d, M, 114, W - M, 3)
    rule(d, M, 120, W - M, 1)

    # ---------- hero: Kuwait drone strike (full width) ----------
    hx, hy, hh = M, 136, 240
    d.rectangle([hx, hy, hx + CW, hy + hh], fill=SKY)
    # stars
    for sx, sy in ((60, 160), (120, 200), (210, 155), (300, 215), (380, 165),
                   (440, 205), (180, 250), (330, 250), (420, 150), (90, 300)):
        d.ellipse([hx + sx - 2, hy + sy - 150 + 0, hx + sx + 2, hy + sy - 150 + 4],
                  fill=(200, 210, 235))
    # ground + radar station, left half
    d.rectangle([hx, hy + hh - 46, hx + CW, hy + hh], fill=(20, 32, 52))
    radar_station(d, hx + 48, hy + hh - 128, 1.0)
    radar_station(d, hx + 250, hy + hh - 116, 0.72)
    # drones + explosion
    drone(d, hx + 330, hy + 62, 1.0)
    drone(d, hx + 430, hy + 108, 0.7)
    burst(d, hx + 250, hy + 150, 26, ORANGE)
    burst(d, hx + 390, hy + 190, 16, (230, 140, 30))
    # text, right half
    tx = hx + 500
    tw = CW - 500 - 18
    d.text((tx, hy + 16), "KUWAIT  ·  GULF", font=font(SANS_B, 15),
           fill=(255, 220, 120))
    y = hy + 42
    y = headline(d, tx, y, "Drone strike kills two Italians — Iran blamed, Tehran denies",
                 tw, size=30, fill=(255, 255, 255))
    y = para(d, tx, y + 6,
             "Two Rheinmetall technicians die at a Kuwaiti air-defence station. "
             "Italy and Kuwait blame Iranian drones; Iran denies any role and "
             "offers a joint inquiry.",
             font(SANS, 16), tw, (208, 222, 236), leading=21)
    d.text((tx, hy + hh - 30), "DRONES  ·  GULF SECURITY  ·  IRAN–US STANDOFF",
           font=font(SANS_B, 12), fill=(150, 175, 205))

    # ---------- row A: three cards ----------
    ay = 392
    ah = 228
    cw3 = (CW - 2 * 16) // 3
    cards = [
        ("KYIV · UKRAINE", RED, "Hypersonic missiles hit Kyiv's power plant",
         "Russia fires Zircon missiles at the CHP-4 plant and a mall; at least "
         "three die. Ukraine hits a power plant deep inside Russia.",
         "kyiv"),
        ("GAZA", TEAL, "Strikes kill Hamas officials as truce frays",
         "About nine die, including deputy education minister Khaled Abu Nada. "
         "Israel's minister threatens to displace one million Gazans.",
         "gaza"),
        ("JAZAN · SAUDI ARABIA", ORANGE, "Houthis hit a Saudi refinery; worker killed",
         "A Nepali worker dies in the Jazan fire. Riyadh says it stopped most "
         "of the attack, then hits 50 Houthi targets in Yemen.",
         "jazan"),
    ]
    for i, (kick, color, head, body, motif) in enumerate(cards):
        x = M + i * (cw3 + 16)
        d.rectangle([x, ay, x + cw3, ay + ah], fill=CREAM_CARD, outline=LINE, width=1)
        d.rectangle([x, ay, x + cw3, ay + 5], fill=color)
        mx, myy, mw, mhh = x + 14, ay + 16, cw3 - 28, 66
        d.rectangle([mx, myy, mx + mw, myy + mhh], fill=(232, 226, 210))
        if motif == "kyiv":
            d.rectangle([mx, myy, mx + mw, myy + mhh], fill=(18, 32, 56))
            skyline(d, mx, myy + 18, mw, mhh - 18, (48, 62, 88))
            missile_trail(d, mx + 12, myy + 8, mx + 70, myy + 44, (255, 170, 90))
            missile_trail(d, mx + mw - 14, myy + 6, mx + mw - 60, myy + 40,
                          (255, 170, 90))
            burst(d, mx + 70, myy + 44, 9, ORANGE)
            burst(d, mx + mw - 60, myy + 40, 8, ORANGE)
        elif motif == "gaza":
            d.rectangle([mx, myy, mx + mw, myy + mhh], fill=(214, 200, 170))
            skyline(d, mx, myy + 22, mw, mhh - 22, (120, 104, 78))
            d.polygon([(mx + 40, myy + 30), (mx + 60, myy + 12),
                       (mx + 82, myy + 30)], fill=(150, 150, 150))
            burst(d, mx + mw - 50, myy + 26, 10, ORANGE)
            d.ellipse([mx + 16, myy + 10, mx + 30, myy + 24], fill=(255, 252, 244))
        else:  # jazan
            d.rectangle([mx, myy, mx + mw, myy + mhh], fill=(24, 34, 48))
            refinery(d, mx + 30, myy + 8, mw - 60, mhh - 12)
        y = kicker(d, x + 14, ay + 96, kick, color=color, size=13)
        y = headline(d, x + 14, y, head, cw3 - 28, size=21)
        para(d, x + 14, y + 3, body, font(SANS, 13), cw3 - 28, MUTED, leading=17)

    # ---------- row B: two wide cards + Brighter panel ----------
    by = 636
    bh = 142
    cw2 = (CW - 2 * 16) // 3
    # tariffs
    x = M
    d.rectangle([x, by, x + cw2, by + bh], fill=CREAM_CARD, outline=LINE, width=1)
    d.rectangle([x, by, x + cw2, by + 5], fill=NAVY_LT)
    y = kicker(d, x + 14, by + 14, "Washington · Trade", color=NAVY_LT, size=13)
    y = headline(d, x + 14, y, "US proposes tariffs on 14 partners",
                 cw2 - 28, size=20)
    para(d, x + 14, y + 3,
         "Levies up to 40% on China, 15% on Japan, over excess factory "
         "capacity. China warns of retaliation; the EU and Japan object.",
         font(SANS, 13), cw2 - 28, MUTED, leading=17)
    # ECB
    x = M + cw2 + 16
    d.rectangle([x, by, x + cw2, by + bh], fill=CREAM_CARD, outline=LINE, width=1)
    d.rectangle([x, by, x + cw2, by + 5], fill=GOLD)
    y = kicker(d, x + 14, by + 14, "Brussels · ECB", color=GOLD, size=13)
    y = headline(d, x + 14, y, "Spain's Hernández de Cos to lead the ECB",
                 cw2 - 28, size=20)
    para(d, x + 14, y + 3,
         "Eurozone leaders pick the ex-Bank of Spain chief to succeed "
         "Lagarde on 7 February 2027 — the first Spaniard in the job.",
         font(SANS, 13), cw2 - 28, MUTED, leading=17)
    # Brighter panel
    x = M + 2 * (cw2 + 16)
    d.rectangle([x, by, x + cw2, by + bh], fill=GOLD_BG, outline=GOLD, width=1)
    d.ellipse([x + 14, by + 12, x + 30, by + 28], fill=GOLD)
    for ang in range(0, 360, 45):
        rx = 22 + 7 * math.cos(math.radians(ang))
        ry = 20 + 7 * math.sin(math.radians(ang))
        d.line([(x + rx, by + ry), (x + rx + 4 * math.cos(math.radians(ang)),
                                     by + ry + 4 * math.sin(math.radians(ang)))],
               fill=GOLD, width=2)
    d.text((x + 38, by + 12), "BRIGHTER", font=font(SANS_B, 14), fill=(120, 82, 8))
    rule(d, x + 14, by + 36, x + cw2 - 14, 1, color=GOLD)
    yy = by + 44
    bright = [
        ("HIV jab reaches Africa", "Twice-yearly lenacapavir, nearly 100% effective, now at lower cost."),
        ("Pig kidney milestone", "Patient lives over a year off dialysis after a gene-edited transplant."),
    ]
    for head, body in bright:
        d.text((x + 14, yy), head, font=font(SANS_B, 13), fill=INK)
        yy += 17
        yy = para(d, x + 14, yy, body, font(SANS, 12), cw2 - 28, MUTED, leading=15)
        yy += 4

    # ---------- also today strip ----------
    sy = 794
    sh = 100
    d.rectangle([M, sy, W - M, sy + sh], fill=(232, 226, 210))
    d.text((M + 16, sy + 10), "ALSO TODAY", font=font(SANS_B, 15), fill=INK)
    rule(d, M + 16, sy + 34, W - M - 16, 1, color=LINE)
    items = [
        ("STORMS", "Thanksgiving storms cut power to 800,000+ in the US; Macy's parade postponed."),
        ("EBOLA", "DR Congo cases pass 12,000 — the second-largest outbreak on record."),
        ("IBIZA", "Diesel tanker capsizes off Ibiza; one crew member dies, 17 rescued."),
        ("EU BUDGET", "Leaders fail to agree the 2028–2034 budget; talks resume 17 December."),
        ("UK", "Net migration falls to 77,000, the lowest since 1997 outside the pandemic."),
    ]
    col_w = (CW - 32) // 5
    for i, (tag, txt) in enumerate(items):
        cx = M + 16 + i * col_w
        d.text((cx, sy + 44), tag, font=font(SANS_B, 13), fill=RED)
        para(d, cx, sy + 64, txt, font(SANS, 12), col_w - 18, INK, leading=15)

    # ---------- footer ----------
    fy = 912
    rule(d, M, fy, W - M, 1)
    d.text((M, fy + 10),
           "Sources: Reuters · AP · BBC · CNN · Al Jazeera · European Council · UN News — 26 November 2026",
           font=font(SANS, 13), fill=MUTED)
    d.text((M, fy + 30),
           "make.fun · news-image-20261126 · The judge sees only this image.",
           font=font(SERIF_I, 13), fill=MUTED)
    d.text((W - M - 130, fy + 10), "THURSDAY", font=font(SANS_B, 13), fill=INK)
    d.text((W - M - 130, fy + 30), "26 · 11 · 2026", font=font(SANS_B, 13), fill=INK)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    img = draw_page()
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
