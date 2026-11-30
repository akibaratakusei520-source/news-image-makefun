#!/usr/bin/env python3
"""Draw the entry image for make.fun's 'Sum up 29 November's world news in one
image' bounty: a one-page newspaper front page for Sunday 29 November 2026.

Every headline below was reported on 29 Nov 2026 (see README.md for sources).
Rendered with PIL at 1024x1024, flat colours, big type: it must stay legible
when the judge sees it small.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 35, 27)
BLUE = (29, 78, 137)
GOLD = (197, 141, 26)
GREY = (92, 88, 80)
CARD = (255, 253, 248)
LINE = (203, 196, 182)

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


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 104], fill=INK)
d.text((36, 16), "THE WORLD IN ONE DAY", font=font(SERIFB, 42), fill=(247, 243, 234))
d.text((W - 36, 22), "make.fun daily news", font=font(SANS, 22), fill=(198, 190, 172), anchor="ra")
d.text((W - 36, 54), "one page · one day", font=font(SANS, 22), fill=(198, 190, 172), anchor="ra")
d.rectangle([0, 104, W, 111], fill=RED)
d.text((36, 124), "SUNDAY 29 NOVEMBER 2026", font=font(SANSB, 50), fill=RED)
d.text((36, 186), "The day's world news, summed up on a single page", font=font(SANS, 24), fill=GREY)
d.line([36, 222, W - 36, 222], fill=LINE, width=2)

# ---------- lead story: Spain ----------
LY = 236
d.rectangle([36, LY, W - 36, LY + 182], fill=CARD, outline=LINE, width=2)
bx, by = 62, LY + 30
d.rectangle([bx, by + 38, bx + 118, by + 120], outline=INK, width=5)
d.rectangle([bx + 16, by + 54, bx + 102, by + 66], fill=INK)
d.polygon([(bx + 26, by), (bx + 92, by), (bx + 80, by + 40), (bx + 38, by + 40)], outline=INK, width=5)
d.rectangle([bx + 27, by + 5, bx + 91, by + 14], fill=RED)
d.rectangle([bx + 27, by + 18, bx + 91, by + 27], fill=GOLD)
d.text((216, LY + 14), "ELECTION IN SPAIN", font=font(SANSB, 22), fill=RED)
d.text((216, LY + 42), "SPAIN TURNS RIGHT", font=font(SANSB, 44), fill=INK)
lead = ("Sánchez concedes defeat as the conservative PP and Vox win a majority "
        "— a vote dominated by housing costs and immigration.")
for i, ln in enumerate(wrap(d, lead, font(SANS, 24), 736)):
    d.text((216, LY + 100 + i * 29), ln, font=font(SANS, 24), fill=(58, 55, 50))

# ---------- story tiles ----------
def tile(x, y, w_, tag, color, head, body, motif):
    d.rectangle([x, y, x + w_, y + 160], fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + w_, y + 8], fill=color)
    d.text((x + 18, y + 15), tag, font=font(SANSB, 19), fill=color)
    yy = y + 40
    for ln in wrap(d, head, font(SANSB, 26), w_ - 112):
        d.text((x + 18, yy), ln, font=font(SANSB, 26), fill=INK)
        yy += 31
    for ln in wrap(d, body, font(SANS, 20), w_ - 36):
        d.text((x + 18, yy + 3), ln, font=font(SANS, 20), fill=(58, 55, 50))
        yy += 24
    motif(x + w_ - 76, y + 16)


def wave_motif(x, y):
    pts = [(x, y + 26), (x + 10, y + 26), (x + 15, y + 6), (x + 22, y + 46),
           (x + 28, y + 15), (x + 34, y + 38), (x + 41, y + 26), (x + 54, y + 26)]
    d.line(pts, fill=RED, width=4)


def shield_motif(x, y):
    d.polygon([(x + 24, y), (x + 48, y + 8), (x + 48, y + 29), (x + 24, y + 50), (x, y + 29), (x, y + 8)], outline=BLUE, width=4)
    d.line([x + 13, y + 24, x + 21, y + 33, x + 36, y + 15], fill=BLUE, width=4)


def drone_motif(x, y):
    for cx, cy in [(x + 7, y + 7), (x + 45, y + 7), (x + 7, y + 38), (x + 45, y + 38)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], outline=INK, width=3)
    d.line([x + 7, y + 7, x + 45, y + 38], fill=INK, width=3)
    d.line([x + 45, y + 7, x + 7, y + 38], fill=INK, width=3)
    d.rectangle([x + 21, y + 17, x + 31, y + 27], fill=RED)


def bank_motif(x, y):
    d.polygon([(x, y + 12), (x + 26, y), (x + 52, y + 12)], outline=INK, width=4)
    for i in range(3):
        cx = x + 7 + i * 17
        d.line([cx, y + 19, cx, y + 41], fill=INK, width=4)
    d.line([x - 2, y + 48, x + 54, y + 48], fill=INK, width=4)
    d.line([x + 26, y + 17, x + 31, y + 29, x + 24, y + 38], fill=RED, width=3)


def rain_motif(x, y):
    d.arc([x, y, x + 50, y + 30], 180, 360, fill=BLUE, width=4)
    d.line([x, y + 15, x + 50, y + 15], fill=BLUE, width=4)
    for i in range(3):
        rx = x + 9 + i * 15
        d.line([rx, y + 24, rx - 4, y + 38], fill=BLUE, width=3)
    d.arc([x + 2, y + 38, x + 26, y + 52], 0, 180, fill=BLUE, width=3)
    d.arc([x + 24, y + 38, x + 48, y + 52], 0, 180, fill=BLUE, width=3)


def atom_motif(x, y):
    ring = Image.new("RGBA", (52, 52), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    rd.ellipse([3, 16, 49, 36], outline=GOLD + (255,), width=3)
    for ang in (0, 60, 120):
        img.paste(ring.rotate(ang), (x, y), ring.rotate(ang))
    d.ellipse([x + 21, y + 21, x + 30, y + 30], fill=GOLD)


TW = (W - 72 - 18) // 2
TY = 430
tile(36, TY, TW, "EARTHQUAKE · LOS ANGELES", RED, "5.0 QUAKE, 90+ AFTERSHOCKS",
     "Off Manhattan Beach; a 6.2 quake also strikes Russia's Kamchatka.", wave_motif)
tile(36 + TW + 18, TY, TW, "MIDDLE EAST", BLUE, "PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
     "To defend the kingdom as Houthi attacks grow.", shield_motif)
TY2 = TY + 172
tile(36, TY2, TW, "UKRAINE WAR", INK, "1,200 DRONES DOWNED IN A DAY",
     "Russia claims the interceptions; Kyiv reports at least 9 killed.", drone_motif)
tile(36 + TW + 18, TY2, TW, "US ECONOMY", GOLD, "BIGGEST BANK FAILURE SINCE 2024",
     "United Fidelity seized; First Citizens takes over its 22 branches.", bank_motif)
TY3 = TY2 + 172
tile(36, TY3, TW, "SOUTH AMERICA · WEATHER", BLUE, "EL NIÑO FLOODS SWAMP PERU",
     "Rivers overflow in Peru and Ecuador; streets waist-high in water.", rain_motif)
tile(36 + TW + 18, TY3, TW, "TAIWAN VOTES", GOLD, "TAIWAN BACKS NUCLEAR RESTART",
     "Opposition keeps Taipei; 'nuclear-free homeland' policy ends.", atom_motif)

# ---------- ticker ----------
BY = 946
d.rectangle([0, BY, W, H], fill=INK)
ticker = [
    "ALSO THAT DAY · Netanyahu–Eisenkot rotation talks collapse · Thanksgiving travel: 3M+ flyers,",
    "4,300 Saturday flights delayed · Black Friday online sales hit $13.1B · WHO: measles 'is back'",
    "as the fight falters · Ebola deaths pass 6,000 in DR Congo · strikes continue in Gaza",
]
for i, t in enumerate(ticker):
    d.text((36, BY + 8 + i * 25), t, font=font(SANS, 21), fill=(232, 226, 212))

img.save("/home/hatch/workspace/makefun/news-image-entry/entry.png", optimize=True)
print("saved entry.png")
