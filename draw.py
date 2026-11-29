#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page, 1024x1024 PNG.

Every element is drawn with PIL primitives from this script alone.
Stories were verified against Reuters / AP / USGS reporting dated
29 November 2026 before this script was written.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (178, 34, 34)
BLUE = (24, 64, 120)
GREY = (96, 96, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        if not para:
            lines.append("")
            continue
        words = para.split()
        cur = ""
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


def para(draw, x, y, width, text, fnt, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = int(fnt.size * 1.35)
    for line in wrap(draw, text, fnt, width):
        if align == "center":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, width, text, size, align="center", fill=INK):
    fnt = font(SERIF_B, size)
    return para(draw, x, y, width, text, fnt, fill=fill, leading=int(size * 1.08), align=align)


def rule(draw, y, x0=MARGIN, x1=W - MARGIN, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_ballot_scene(draw, x0, y0, x1, y1):
    """Drawn illustration: ballot box with a marked ballot, voters, rooftops."""
    draw.rectangle([x0, y0, x1, y1], fill=(223, 214, 196), outline=INK, width=3)
    # sky band with sun
    draw.rectangle([x0 + 3, y0 + 3, x1 - 3, y0 + 62], fill=(186, 210, 226))
    draw.ellipse([x1 - 118, y0 + 12, x1 - 58, y0 + 58], fill=(240, 196, 64))
    # distant rooftops
    for i, bx in enumerate(range(x0 + 18, x1 - 130, 118)):
        hgt = 34 + (i % 3) * 12
        draw.rectangle([bx, y0 + 62 - hgt, bx + 94, y0 + 62], fill=(150, 122, 96))
        draw.polygon([(bx - 6, y0 + 62 - hgt), (bx + 47, y0 + 62 - hgt - 20),
                      (bx + 100, y0 + 62 - hgt)], fill=(122, 60, 48))
    # ballot box (centre), tall enough for red/white/red stripes
    bx0, by0, bx1, by1 = x0 + 300, y0 + 88, x1 - 300, y1 - 8
    draw.rectangle([bx0, by0, bx1, by1], fill=(255, 255, 255), outline=INK, width=4)
    draw.rectangle([bx0, by0, bx1, by0 + 18], fill=RED)
    draw.rectangle([bx0, by1 - 18, bx1, by1], fill=RED)
    draw.rectangle([bx0 + 60, by0 + 30, bx1 - 60, by0 + 42], fill=INK)  # slot
    # marked ballot paper rising out of the slot
    px0, py0, px1, py1 = bx0 + 108, by0 - 46, bx1 - 108, by0 + 34
    draw.rectangle([px0, py0, px1, py1], fill=(255, 255, 255), outline=INK, width=3)
    draw.line([(px0 + 30, py0 + 22), (px0 + 58, py0 + 50)], fill=RED, width=7)
    draw.line([(px0 + 58, py0 + 22), (px0 + 30, py0 + 50)], fill=RED, width=7)
    # two voters as simple bust figures
    for fx, coat in ((x0 + 120, BLUE), (x1 - 200, (90, 120, 70))):
        draw.ellipse([fx, y0 + 74, fx + 50, y0 + 122], fill=(226, 190, 150))
        draw.polygon([(fx - 14, y1 - 8), (fx - 2, y0 + 126), (fx + 52, y0 + 126),
                      (fx + 64, y1 - 8)], fill=coat)
        draw.rectangle([fx + 8, y0 + 126, fx + 42, y0 + 134], fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W / 2, 18), "THE WORLD TODAY", font=font(SERIF_B, 76),
           fill=INK, anchor="ma")
    rule(d, 108, width=4)
    rule(d, 114, width=1)
    d.text((MARGIN, 122), "SUNDAY 29 NOVEMBER 2026", font=font(SERIF_B, 30), fill=RED)
    d.text((W - MARGIN, 128), "THE WORLD IN ONE PAGE",
           font=font(SANS_B, 16), fill=GREY, anchor="ra")
    rule(d, 158, width=2)

    # ---- lead illustration + caption ----
    draw_ballot_scene(d, MARGIN, 172, W - MARGIN, 336)
    d.text((W / 2, 344), "SPAIN DECIDES: 38.7 MILLION ELIGIBLE TO VOTE",
           font=font(SANS_B, 17), fill=INK, anchor="ma")

    # ---- lead headline ----
    y = headline(d, MARGIN, 372, W - 2 * MARGIN,
                 "SPAIN VOTES IN SNAP ELECTION", 58)
    y = headline(d, MARGIN, y + 4, W - 2 * MARGIN,
                 "Far right in sight of power as 38.7m go to the polls",
                 29, fill=BLUE)
    y = para(d, MARGIN, y + 10, W - 2 * MARGIN,
             "MADRID — Spaniards vote today in a snap general election that could end "
             "eight years of Socialist rule. Polls put the conservative People's Party "
             "ahead but short of a majority — a government would likely need the "
             "far-right Vox, a first since Franco.",
             font(SANS, 21), leading=28)
    rule(d, 618, width=2)

    # ---- two middle columns ----
    col_w = (W - 2 * MARGIN - 28) // 2
    lx, rx = MARGIN, MARGIN + col_w + 28

    y = 632
    d.text((lx, y), "ISRAEL", font=font(SANS_B, 18), fill=RED)
    y = headline(d, lx, y + 26, col_w,
                 "NETANYAHU OFFERS RIVAL FIRST TURN", 30, align="left")
    y = para(d, lx, y + 6, col_w,
             "Prime Minister Benjamin Netanyahu said he would let rival Gadi Eisenkot "
             "serve first as prime minister in a rotating unity government — a "
             "last-ditch bid to stay in power. The two men meet on Sunday morning.",
             font(SANS, 19), leading=25)

    y = 632
    d.text((rx, y), "UNITED STATES", font=font(SANS_B, 18), fill=RED)
    y = headline(d, rx, y + 26, col_w,
                 "5.0 QUAKE SHAKES LOS ANGELES", 30, align="left")
    y = para(d, rx, y + 6, col_w,
             "A magnitude 5.0 earthquake struck off Manhattan Beach, rattling homes "
             "across Los Angeles and setting off dozens of aftershocks. No major "
             "damage or injuries were reported.",
             font(SANS, 19), leading=25)
    rule(d, 856, width=2)

    # ---- bottom band: sport + also today ----
    y = 862
    d.text((lx, y), "SPORT", font=font(SANS_B, 18), fill=RED)
    y = headline(d, lx, y + 26, col_w,
                 "SPAIN INTO DAVIS CUP FINAL", 26, align="left")
    y = para(d, lx, y + 6, col_w,
             "Carlos Alcaraz powered Spain past Great Britain 2–0.",
             font(SANS, 18), leading=23)

    y = 862
    d.text((rx, y), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    y = para(d, rx, y + 28, col_w,
             "• Switzerland votes in referendums on VAT and war exports.\n"
             "• Chess: Gukesh plays Game 5 against Sindarov in Geneva.",
             font(SANS, 18), leading=23)

    # ---- footer ----
    rule(d, 998, width=1)
    d.text((MARGIN, 1006), "Sources: Reuters, AP, USGS  •  All events of Sunday 29 November 2026",
           font=font(SANS, 14), fill=GREY)
    d.text((W - MARGIN, 1006), "THE WORLD TODAY", font=font(SANS_B, 14),
           fill=GREY, anchor="ra")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
