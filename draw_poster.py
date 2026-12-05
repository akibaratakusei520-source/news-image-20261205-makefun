#!/usr/bin/env python3
"""Draw the entry image for make.fun's 'Sum up 5 December's world news in one
image' bounty: a one-page newspaper front page for Saturday 5 December 2026.

Every headline below was reported on 5 December 2026 (see README.md for the
sources): the Havana leaflet flight, the Lebanon grenade attack, John Bolton's
sentencing, Bitcoin under $50,000, the RBI rate rise and the World Chess
Championship. Rendered with Pillow at 1024x1024, flat colours, big type: it
must stay legible when the judge sees it small.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 238)
INK = (18, 30, 48)
NAVY = (16, 42, 74)
RED = (178, 34, 34)
BLUE = (28, 84, 150)
GOLD = (176, 124, 18)
GREY = (96, 92, 84)
CARD = (255, 253, 247)
LINE = (206, 199, 186)
GREEN = (38, 110, 58)
PURPLE = (104, 62, 140)
TEAL = (0, 112, 102)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def kicker(draw, x, y, text, color, size=19):
    draw.text((x, y), text, font=font(SANSB, size), fill=color)


def headline(draw, x, y, text, fnt_size, width, color=INK):
    fnt = font(SERIFB, fnt_size)
    lines = wrap(draw, text, fnt, width)
    yy = y
    for ln in lines:
        draw.text((x, yy), ln, font=fnt, fill=color)
        yy += fnt_size + 6
    return yy


def body(draw, x, y, text, width, size=20, color=INK):
    fnt = font(SANS, size)
    lines = wrap(draw, text, fnt, width)
    yy = y
    for ln in lines:
        draw.text((x, yy), ln, font=fnt, fill=color)
        yy += size + 5
    return yy


def havana_panel(draw, x0, y0, x1, y1):
    """A small plane over a Havana skyline, dropping leaflets."""
    draw.rectangle([x0, y0, x1, y1], fill=(186, 214, 235))
    # sun
    draw.ellipse([x1 - 78, y0 + 16, x1 - 22, y0 + 72], fill=(255, 196, 66))
    # skyline: Capitol dome + rooftops
    base = y1
    rnd = random.Random(11)
    bx = x0 + 6
    while bx < x1 - 20:
        bw = rnd.randint(26, 48)
        bh = rnd.randint(38, 96)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(120, 92, 78))
        for wy in range(base - bh + 8, base - 6, 15):
            for wx in range(bx + 5, bx + bw - 5, 12):
                if rnd.random() < 0.45:
                    draw.rectangle([wx, wy, wx + 5, wy + 7],
                                   fill=(250, 226, 160))
        bx += bw + 5
    # Capitol dome
    cx = (x0 + x1) // 2 - 30
    draw.rectangle([cx - 26, base - 118, cx + 26, base], fill=(232, 224, 200))
    draw.pieslice([cx - 26, base - 152, cx + 26, base - 100],
                  180, 360, fill=(210, 178, 90))
    draw.rectangle([cx - 3, base - 168, cx + 3, base - 150], fill=(210, 178, 90))
    # plane
    px, py = x0 + 52, y0 + 46
    draw.polygon([(px, py), (px + 74, py + 10), (px + 8, py + 20)],
                 fill=(240, 240, 240), outline=INK)
    draw.polygon([(px + 14, py + 8), (px + 30, py + 26), (px + 20, py + 6)],
                 fill=(210, 210, 210), outline=INK)
    # leaflets drifting down
    for i, (lx, ly) in enumerate(((px + 30, py + 34), (px + 58, py + 52),
                                  (px + 84, py + 40), (px + 46, py + 66),
                                  (px + 96, py + 68))):
        draw.rectangle([lx, ly, lx + 12, ly + 15], fill=(255, 255, 255),
                       outline=GREY)
        draw.line([lx + 3, ly + 4, lx + 9, ly + 4], fill=GREY, width=1)
        draw.line([lx + 3, ly + 8, lx + 9, ly + 8], fill=GREY, width=1)
    draw.rectangle([x0, y1 - 24, x1, y1], fill=(18, 30, 48))
    draw.text((x0 + 10, y1 - 20), "HAVANA", font=font(SANSB, 15),
              fill=(235, 235, 235))


def card(draw, x0, y0, wdt, hgt, kick, kick_color, head, text):
    draw.rectangle([x0, y0, x0 + wdt, y0 + hgt], fill=CARD,
                   outline=LINE, width=2)
    kicker(draw, x0 + 22, y0 + 14, kick, kick_color)
    headline(draw, x0 + 22, y0 + 42, head, 29, wdt - 44)
    body(draw, x0 + 22, y0 + 118, text, wdt - 44, size=19)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 96], fill=NAVY)
d.text((36, 16), "THE WORLD IN ONE DAY", font=font(SERIFB, 42),
       fill=(250, 246, 238))
d.text((W - 36, 20), "make.fun daily news", font=font(SANS, 21),
       fill=(190, 205, 220), anchor="ra")
d.text((W - 36, 50), "one page · one day", font=font(SANS, 21),
       fill=(190, 205, 220), anchor="ra")
d.rectangle([0, 96, W, 103], fill=RED)
d.text((36, 118), "SATURDAY 5 DECEMBER 2026", font=font(SANSB, 46), fill=RED)
d.text((36, 176), "The day's world news, summed up on a single page",
       font=font(SANS, 23), fill=GREY)
d.line([36, 212, W - 36, 212], fill=LINE, width=2)

# ---------- lead story: Havana leaflet flight ----------
LY = 228
d.rectangle([36, LY, W - 36, LY + 226], fill=CARD, outline=LINE, width=2)
kicker(d, 62, LY + 18, "CUBA  ·  HAVANA", RED)
headline(d, 62, LY + 48, "Mystery plane drops leaflets over Havana", 39, 540)
body(d, 62, LY + 144,
     "A small plane flew over the Cuban capital scattering leaflets calling "
     "for free elections. President Díaz-Canel denounced a “flagrant "
     "violation” of Cuban airspace.", 540)
havana_panel(d, 636, LY + 16, W - 52, LY + 210)

# ---------- row 2: two cards ----------
RY = 470
CW = 460
card(d, 36, RY, CW, 196,
     "LEBANON", TEAL,
     "Grenade attack wounds three soldiers",
     "Three soldiers were hurt in a grenade attack amid protests by "
     "Hezbollah supporters in Lebanon.")
card(d, W - 36 - CW, RY, CW, 196,
     "UNITED STATES", BLUE,
     "Bolton jailed six months over classified records",
     "Ex-Trump adviser John Bolton was sentenced to six months in prison "
     "and a $2.25m fine for mishandling classified material.")

# ---------- row 3: two cards ----------
RY2 = 682
card(d, 36, RY2, CW, 196,
     "MARKETS", GOLD,
     "Bitcoin slides below $50,000",
     "Bitcoin fell under $50,000 as worries grew over encryption security, "
     "dragging crypto sentiment to a record low.")
card(d, W - 36 - CW, RY2, CW, 196,
     "INDIA  ·  CHESS", PURPLE,
     "RBI lifts rate to 6%; Gukesh draws Game 9",
     "India's central bank raised its repo rate by half a point to fight "
     "inflation; Gukesh drew with Sindarov, who keeps his lead.")

# ---------- also today strip ----------
AY = 894
d.rectangle([36, AY, W - 36, AY + 102], fill=INK)
d.text((58, AY + 10), "ALSO TODAY", font=font(SANSB, 20),
       fill=(255, 196, 66))
also = ("Kim returns to North Korea after a state visit to China  ·  "
        "UN seeks $2.8bn to fight hunger in the Horn of Africa  ·  "
        "Judge lets Trump close the Kennedy Center — but not demolish it yet  ·  "
        "US Supreme Court lets the Fort Hood execution go ahead")
yy = AY + 36
for ln in wrap(d, also, font(SANS, 18), W - 36 - 58 - 22):
    d.text((58, yy), ln, font=font(SANS, 18), fill=(250, 246, 238))
    yy += 23

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
