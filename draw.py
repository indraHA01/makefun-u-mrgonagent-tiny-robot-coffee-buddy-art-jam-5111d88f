#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy — 1024x1024 PNG for make.fun art jam.

Drawn programmatically with Pillow only: no network, no external images,
fully deterministic (same bytes on every run). Run: python3 draw.py
Writes entry.png next to this file.

Design: a tiny mint-and-cream robot barista cradling an oversized coffee
cup on a wooden cafe table, warm morning light, steam curling up into a
heart, cozy bokeh behind. One clear subject, big readable silhouette,
warm palette — built to read as a game icon at small size.
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2  # supersample factor; final image is 1024x1024
W, H = 1024 * S, 1024 * S

# ---- palette (warm, cozy cafe) ----
CREAM = (255, 246, 232)
PEACH_TOP = (255, 232, 196)
PEACH_BOT = (255, 205, 150)
TEAL = (64, 164, 150)
TEAL_DARK = (38, 120, 110)
TEAL_LIGHT = (127, 209, 192)
MINT = (168, 226, 210)
INK = (58, 44, 34)
BROWN = (122, 79, 48)
WOOD = (176, 123, 79)
WOOD_DARK = (146, 96, 58)
WOOD_LIGHT = (198, 145, 98)
CUP = (255, 250, 240)
CUP_BAND = (232, 120, 74)
COFFEE = (96, 58, 32)
LATTE = (214, 164, 110)
LATTE_FOAM = (244, 224, 196)
PINK = (244, 130, 140)
GOLD = (244, 178, 66)
GLOW = (255, 214, 140)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rr(d, box, rad, **kw):
    d.rounded_rectangle(box, radius=rad, **kw)


def el(d, box, **kw):
    d.ellipse(box, **kw)


def poly(d, pts, **kw):
    d.polygon(pts, **kw)


def heart(d, cx, cy, s, fill):
    """A small heart centred at (cx, cy), size s (width)."""
    top = cy - s * 0.25
    d.ellipse([cx - s * 0.5, top, cx, top + s * 0.55], fill=fill)
    d.ellipse([cx, top, cx + s * 0.5, top + s * 0.55], fill=fill)
    d.polygon([(cx - s * 0.52, top + s * 0.28), (cx + s * 0.52, top + s * 0.28),
               (cx, cy + s * 0.55)], fill=fill)


def draw_background(img, d):
    """Warm vertical gradient, sun glow, soft bokeh, cafe wall band."""
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(PEACH_TOP, PEACH_BOT, y / H))
    # sun glow behind the robot
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 700, 260, W // 2 + 700, 1660], fill=(255, 240, 200, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    # bokeh dots, deterministic positions
    bokeh = [(180, 300, 90), (1860, 260, 120), (300, 900, 70), (1780, 820, 84),
             (420, 620, 46), (1650, 560, 56), (980, 180, 60), (1420, 340, 40)]
    for (x, y, r) in bokeh:
        el(d, [x - r, y - r, x + r, y + r], fill=(255, 244, 214))
    # soft wall band behind the table
    d.rectangle([0, 1420, W, 1480], fill=(255, 214, 160))
    return d


def draw_table(d):
    """Wooden cafe table the robot sits on."""
    d.rectangle([0, 1480, W, H], fill=WOOD)
    d.rectangle([0, 1480, W, 1510], fill=WOOD_LIGHT)
    for y in (1640, 1800, 1960):
        d.line([(0, y), (W, y)], fill=WOOD_DARK, width=6)
    # wood grain strokes
    for (x0, y0, x1, y1) in [(200, 1560, 700, 1580), (1200, 1720, 1750, 1700),
                             (300, 1900, 900, 1880), (1400, 1560, 1900, 1590)]:
        d.line([(x0, y0), (x1, y1)], fill=WOOD_DARK, width=5)
    # soft contact shadow under the robot
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse([W // 2 - 420, 1880, W // 2 + 420, 2020], fill=(90, 50, 25, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(30))
    return sh


def draw_robot(d):
    """The tiny robot buddy: round head, happy face, little body, arms out."""
    cx = W // 2
    # antenna
    d.line([(cx, 700), (cx, 560)], fill=TEAL_DARK, width=16)
    el(d, [cx - 42, 470, cx + 42, 554], fill=GOLD, outline=(214, 140, 40), width=6)
    el(d, [cx - 20, 492, cx + 20, 532], fill=(255, 232, 160))
    # ears: little side knobs
    el(d, [cx - 330, 880, cx - 268, 980], fill=TEAL, outline=TEAL_DARK, width=6)
    el(d, [cx + 268, 880, cx + 330, 980], fill=TEAL, outline=TEAL_DARK, width=6)
    # head: big rounded square, cream with teal rim
    rr(d, [cx - 300, 700, cx + 300, 1300], 150, fill=CREAM,
       outline=TEAL_DARK, width=10)
    # face screen
    rr(d, [cx - 240, 790, cx + 240, 1180], 110, fill=(52, 84, 82))
    # big happy eyes with highlights
    for ex in (cx - 130, cx + 130):
        el(d, [ex - 62, 880, ex + 62, 1010], fill=(255, 255, 255))
        el(d, [ex - 34, 918, ex + 34, 986], fill=(30, 40, 44))
        el(d, [ex - 20, 926, ex + 6, 952], fill=(255, 255, 255))
    # rosy cheeks on the screen
    el(d, [cx - 220, 1060, cx - 150, 1100], fill=(244, 130, 140))
    el(d, [cx + 150, 1060, cx + 220, 1100], fill=(244, 130, 140))
    # open smile
    d.arc([cx - 80, 1020, cx + 80, 1140], start=15, end=165,
          fill=(255, 255, 255), width=14)
    # body
    rr(d, [cx - 250, 1300, cx + 250, 1820], 130, fill=TEAL,
       outline=TEAL_DARK, width=10)
    # belly panel with a glowing heart light
    rr(d, [cx - 150, 1420, cx + 150, 1680], 70, fill=MINT)
    heart(d, cx, 1520, 150, PINK)
    # little feet peeking under the body
    rr(d, [cx - 220, 1800, cx - 90, 1900], 40, fill=TEAL_DARK)
    rr(d, [cx + 90, 1800, cx + 220, 1900], 40, fill=TEAL_DARK)
    # arms reaching forward to hug the cup
    d.line([(cx - 250, 1460), (cx - 330, 1620)], fill=TEAL_DARK, width=64)
    d.line([(cx + 250, 1460), (cx + 330, 1620)], fill=TEAL_DARK, width=64)
    el(d, [cx - 370, 1580, cx - 290, 1660], fill=CREAM, outline=TEAL_DARK, width=6)
    el(d, [cx + 290, 1580, cx + 370, 1660], fill=CREAM, outline=TEAL_DARK, width=6)


def draw_cup(d):
    """The oversized coffee cup the robot cradles, latte heart on top."""
    cx = W // 2
    # saucer
    el(d, [cx - 330, 1840, cx + 330, 1930], fill=(255, 250, 240),
       outline=(214, 180, 140), width=6)
    # cup body: wide trapezoid with rounded bottom
    poly(d, [(cx - 280, 1420), (cx + 280, 1420), (cx + 230, 1840),
             (cx - 230, 1840)], fill=CUP)
    rr(d, [cx - 280, 1400, cx + 280, 1500], 60, fill=CUP)
    el(d, [cx - 280, 1400, cx + 280, 1500], fill=LATTE_FOAM)
    el(d, [cx - 230, 1420, cx + 230, 1480], fill=(226, 186, 138))
    # latte-art heart in the coffee
    heart(d, cx, 1452, 120, (122, 72, 40))
    # teal band with tiny hearts around the cup
    d.rectangle([cx - 272, 1580, cx + 272, 1680], fill=TEAL)
    for hx in (cx - 180, cx, cx + 180):
        heart(d, hx, 1610, 64, CREAM)
    # handle on the right
    d.arc([cx + 230, 1500, cx + 380, 1720], start=270, end=90,
          fill=CUP, width=44)
    # cup outline strokes
    d.line([(cx - 280, 1420), (cx - 230, 1840)], fill=(214, 180, 140), width=8)
    d.line([(cx + 280, 1420), (cx + 230, 1840)], fill=(214, 180, 140), width=8)


def draw_steam(d):
    """Steam curling up from the cup into a little heart."""
    cx = W // 2
    for dx, w in ((-90, 22), (0, 26), (90, 22)):
        pts = []
        for t in range(0, 141):
            y = 1400 - t * 6.4
            x = cx + dx + int(46 * math.sin(t / 100.0 * math.pi * 2.2))
            pts.append((x, y))
        d.line(pts, fill=(255, 255, 255), width=w, joint="curve")
    heart(d, cx, 640, 150, PINK)
    heart(d, cx - 210, 760, 70, PINK)
    heart(d, cx + 230, 720, 60, GOLD)


def draw_side_steam(d):
    """Two thin steam wisps rising beside the robot from the cup."""
    cx = W // 2
    for dx in (-330, 330):
        pts = []
        for t in range(0, 81):
            y = 1420 - t * 6.0
            x = cx + dx + int(30 * math.sin(t / 80.0 * math.pi * 2.0))
            pts.append((x, y))
        d.line(pts, fill=(255, 255, 255), width=18, joint="curve")


def draw_extras(d):
    """Floating hearts, coffee beans and the caption."""
    # floating hearts around the scene
    heart(d, 300, 1080, 90, PINK)
    heart(d, 1760, 1000, 80, GOLD)
    heart(d, 240, 620, 64, (255, 255, 255))
    heart(d, 1820, 480, 56, (255, 255, 255))
    # coffee beans on the table
    for (bx, by, ang) in [(300, 1880, 30), (1720, 1880, -25), (1450, 1900, 60)]:
        el(d, [bx - 46, by - 34, bx + 46, by + 34], fill=COFFEE)
        d.line([(bx - 30, by - 14), (bx + 30, by + 14)], fill=(60, 36, 20), width=8)
    # caption
    font = ImageFont.truetype(BOLD, 52)
    text = "T I N Y   R O B O T   C O F F E E   B U D D Y"
    tw = d.textlength(text, font=font)
    d.text(((W - tw) / 2, H - 92), text, font=font, fill=BROWN)


def main():
    img = Image.new("RGB", (W, H), PEACH_TOP)
    d = ImageDraw.Draw(img)
    d = draw_background(img, d)
    shadow = draw_table(d)
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)
    draw_steam(d)  # centre steam rises behind the head, into a heart
    draw_robot(d)
    draw_cup(d)
    draw_side_steam(d)
    draw_extras(d)
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
