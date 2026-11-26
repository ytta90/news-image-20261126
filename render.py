#!/usr/bin/env python3
"""Render the front page for 26 November 2026 as a 1024x1024 PNG.

A newspaper front page ("The World in One Day") drawn with PIL and the
DejaVu fonts installed on this machine. Deterministic: the same script
always writes the same bytes. Run: python3 render.py -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (17, 17, 17)
PAPER = (247, 242, 232)
RED = (178, 34, 34)
NAVY = (22, 35, 58)
GREY = (96, 92, 84)
RULE = (60, 58, 52)
LIGHT = (233, 226, 212)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x, y, w, color=RULE, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


# ---- icons: small bold pictograms, drawn with plain shapes ----
def icon_ship(d, x, y, s, color):
    # container ship: hull, containers, smoke
    d.rectangle([x, y + s * 0.55, x + s, y + s * 0.78], fill=color)
    d.polygon([(x, y + s * 0.55), (x + s * 0.08, y + s * 0.78),
               (x + s * 0.92, y + s * 0.78), (x + s, y + s * 0.55)],
              fill=color)
    for i, c in enumerate((RED, NAVY, (90, 90, 90))):
        d.rectangle([x + s * (0.12 + i * 0.27), y + s * 0.28,
                     x + s * (0.33 + i * 0.27), y + s * 0.52], fill=c)
    d.rectangle([x + s * 0.68, y + s * 0.18, x + s * 0.74, y + s * 0.52],
                fill=color)
    d.ellipse([x + s * 0.62, y + s * 0.05, x + s * 0.80, y + s * 0.20],
              fill=GREY)
    d.line([(x, y + s * 0.88), (x + s, y + s * 0.88)], fill=color, width=3)
    d.line([(x + s * 0.1, y + s * 0.95), (x + s * 0.9, y + s * 0.95)],
           fill=color, width=2)


def icon_flame(d, x, y, s, color):
    d.polygon([(x + s * 0.5, y), (x + s * 0.82, y + s * 0.42),
               (x + s * 0.95, y + s * 0.72), (x + s * 0.72, y + s * 0.95),
               (x + s * 0.28, y + s * 0.95), (x + s * 0.05, y + s * 0.72),
               (x + s * 0.18, y + s * 0.42)], fill=color)
    d.polygon([(x + s * 0.5, y + s * 0.45), (x + s * 0.68, y + s * 0.66),
               (x + s * 0.5, y + s * 0.88), (x + s * 0.32, y + s * 0.66)],
              fill=PAPER)


def icon_missile(d, x, y, s, color):
    d.polygon([(x + s * 0.5, y), (x + s * 0.68, y + s * 0.45),
               (x + s * 0.68, y + s * 0.85), (x + s * 0.32, y + s * 0.85),
               (x + s * 0.32, y + s * 0.45)], fill=color)
    d.polygon([(x + s * 0.32, y + s * 0.62), (x + s * 0.08, y + s * 0.95),
               (x + s * 0.32, y + s * 0.82)], fill=color)
    d.polygon([(x + s * 0.68, y + s * 0.62), (x + s * 0.92, y + s * 0.95),
               (x + s * 0.68, y + s * 0.82)], fill=color)
    d.polygon([(x + s * 0.42, y + s * 0.85), (x + s * 0.58, y + s * 0.85),
               (x + s * 0.5, y + s)], fill=RED)


def icon_pin(d, x, y, s, color):
    d.ellipse([x + s * 0.2, y, x + s * 0.8, y + s * 0.6], fill=color)
    d.ellipse([x + s * 0.38, y + s * 0.16, x + s * 0.62, y + s * 0.40],
              fill=PAPER)
    d.polygon([(x + s * 0.5, y + s * 0.95), (x + s * 0.28, y + s * 0.52),
               (x + s * 0.72, y + s * 0.52)], fill=color)


def icon_satellite(d, x, y, s, color):
    d.rectangle([x + s * 0.38, y + s * 0.35, x + s * 0.62, y + s * 0.65],
                fill=color)
    d.rectangle([x, y + s * 0.42, x + s * 0.32, y + s * 0.58], fill=NAVY)
    d.rectangle([x + s * 0.68, y + s * 0.42, x + s, y + s * 0.58], fill=NAVY)
    d.line([(x + s * 0.5, y + s * 0.35), (x + s * 0.72, y + s * 0.12)],
           fill=color, width=3)
    d.ellipse([x + s * 0.66, y + s * 0.02, x + s * 0.82, y + s * 0.18],
              outline=color, width=3)
    for i in range(3):
        d.ellipse([x + s * (0.08 + i * 0.3), y + s * 0.78,
                   x + s * (0.16 + i * 0.3), y + s * 0.86], fill=RED)


def icon_chip(d, x, y, s, color):
    d.rectangle([x + s * 0.2, y + s * 0.2, x + s * 0.8, y + s * 0.8],
                fill=color)
    d.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                fill=PAPER)
    for i in range(3):
        px = x + s * (0.3 + i * 0.2)
        d.line([(px, y), (px, y + s * 0.2)], fill=color, width=3)
        d.line([(px, y + s * 0.8), (px, y + s)], fill=color, width=3)
        py = y + s * (0.3 + i * 0.2)
        d.line([(x, py), (x + s * 0.2, py)], fill=color, width=3)
        d.line([(x + s * 0.8, py), (x + s, py)], fill=color, width=3)


ICONS = {
    "ship": icon_ship,
    "flame": icon_flame,
    "missile": icon_missile,
    "pin": icon_pin,
    "satellite": icon_satellite,
    "chip": icon_chip,
}


def story_box(d, x, y, w, h, icon, kicker, headline, summary):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    d.rectangle([x, y, x + w, y + 30], fill=NAVY)
    d.text((x + 10, y + 5), kicker, font=SANS_B(15), fill=(255, 255, 255))
    ICONS[icon](d, x + 12, y + 44, 54, NAVY)
    tx = x + 78
    tw = w - 90
    yy = para(d, tx, y + 42, headline, SERIF_B(22), tw, leading=26)
    para(d, tx, yy + 4, summary, SANS(15), tw, fill=GREY, leading=19)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=SERIF_B(62),
           fill=INK, anchor="ma")
    rule(d, MARGIN, 108, W - 2 * MARGIN, color=RED, width=4)
    rule(d, MARGIN, 116, W - 2 * MARGIN, width=2)
    d.text((W // 2, 128), "THURSDAY  ·  26 NOVEMBER 2026",
           font=SANS_B(26), fill=RED, anchor="ma")
    d.text((W // 2, 160), "One day. One page. The whole world.",
           font=SERIF(19), fill=GREY, anchor="ma")

    # ---- lead story: tariffs ----
    ly = 196
    d.text((MARGIN, ly), "TRADE WAR", font=SANS_B(18), fill=RED)
    hy = para(d, MARGIN, ly + 26, "AMERICA OPENS A NEW TARIFF FRONT",
              SERIF_B(42), 620, leading=48)
    para(d, MARGIN, hy + 8,
         "Washington proposes duties on 14 trading partners over excess "
         "factory output — China, the EU, Japan and India named, with "
         "rates up to 35%.",
         SANS(19), 620, fill=INK, leading=24)
    # lead visual: ship + "14" badge
    vx, vy = 700, ly + 6
    d.rectangle([vx, vy, vx + 288, vy + 196], outline=RULE, width=2)
    d.rectangle([vx, vy, vx + 288, vy + 44], fill=RED)
    d.text((vx + 144, vy + 8), "14 PARTNERS NAMED", font=SANS_B(19),
           fill=(255, 255, 255), anchor="ma")
    icon_ship(d, vx + 96, vy + 62, 96, NAVY)
    d.text((vx + 144, vy + 158), "China · EU · Japan · India",
           font=SANS_B(16), fill=INK, anchor="ma")

    # ---- numbers strip: one line ----
    ny = 412
    rule(d, MARGIN, ny, W - 2 * MARGIN, width=2)
    nums = [("14", "partners face tariffs"),
            ("31", "killed in Cairo fire"),
            ("9", "killed in Gaza strikes"),
            ("5", "Russian jets hit"),
            ("1,000,000", "satellites approved"),
            ("2°C", "above pre-industrial")]
    cw = (W - 2 * MARGIN) // 6
    for i, (n, label) in enumerate(nums):
        cx = MARGIN + i * cw
        d.text((cx + cw // 2, ny + 8), n, font=SERIF_B(26), fill=RED,
               anchor="ma")
        d.text((cx + cw // 2, ny + 42), label, font=SANS(12), fill=GREY,
               anchor="ma")
    rule(d, MARGIN, ny + 66, W - 2 * MARGIN, width=2)

    # ---- story grid: 2 rows x 3 cols ----
    gy = 490
    gw, gh, gap = 308, 200, 12
    stories = [
        ("flame", "MIDDLE EAST",
         "Houthis hit Saudi refinery",
         "Missiles and drones hit Ras Tanura and Saudi ports; Iran "
         "claims mines hit tankers."),
        ("missile", "UKRAINE",
         "Kyiv hit as airbase is struck",
         "Russian missiles wound seven in Kyiv; Ukraine says five jets "
         "destroyed at Savasleyka."),
        ("flame", "EGYPT",
         "Cairo tanker fire kills 31",
         "A fuel tanker overturns and burns on the ring road; about 21 "
         "more people are hurt."),
        ("pin", "GAZA",
         "Nine killed in Gaza strikes",
         "Overnight strikes kill nine, including the Hamas deputy "
         "education minister."),
        ("satellite", "SPACE",
         "SpaceX wins satellite approval",
         "The FCC authorises the Starmind constellation of orbital "
         "data centres."),
        ("chip", "TECH",
         "RAM prices triple",
         "AI data centres swallow supply, squeezing PC buyers ahead of "
         "Black Friday."),
    ]
    for i, (icon, kicker, headline, summary) in enumerate(stories):
        x = MARGIN + (i % 3) * (gw + gap)
        y = gy + (i // 3) * (gh + gap)
        story_box(d, x, y, gw, gh, icon, kicker, headline, summary)

    # ---- also today ----
    ay = gy + 2 * gh + gap + 14
    rule(d, MARGIN, ay, W - 2 * MARGIN, width=2)
    d.text((MARGIN, ay + 10), "ALSO TODAY", font=SANS_B(17), fill=RED)
    para(d, MARGIN, ay + 36,
         "Russia approves its biggest post-Soviet military budget. "
         "Israeli judges urge prosecutors to drop the Netanyahu bribery "
         "case. Solomon Islands signs a security treaty with Australia. "
         "The Ebola toll in DR Congo passes 12,000 cases. The Earth runs "
         "2°C above pre-industrial levels for a sixth straight day.",
         SANS(17), W - 2 * MARGIN, fill=INK, leading=22)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", os.path.getsize("entry.png"), "bytes")


if __name__ == "__main__":
    main()
