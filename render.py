#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Build-time only: run `python3 render.py` in this directory to (re)write
entry.png. The submitted program (main.py) only copies entry.png; it needs
no third-party library. Every story below was reported on Saturday
28 November 2026 (see STATE.md for the sources); nothing here is invented.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 36                      # page margin
CW = W - 2 * M              # content width: 952

PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (166, 30, 34)
NAVY = (30, 58, 95)
SEA = (46, 111, 142)
SEA_DARK = (28, 78, 104)
SKY = (207, 227, 238)
SAND = (232, 221, 192)
GREY = (90, 90, 86)
TINT = (238, 231, 214)
WHITE = (255, 255, 255)
SUN = (232, 164, 60)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, fill=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def centered(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.25)


# ---------------------------------------------------------------- icons

def icon_blast(draw, x, y, s):
    """Schoolhouse under an explosion burst, inside a s x s box."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    # explosion burst
    cx, cy = x + s * 0.50, y + s * 0.26
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        r = s * (0.20 if i % 2 == 0 else 0.10)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=SUN, outline=RED)
    draw.ellipse([cx - s * 0.05, cy - s * 0.05, cx + s * 0.05, cy + s * 0.05],
                 fill=RED)
    # school building
    bx, by = x + s * 0.18, y + s * 0.56
    bw, bh = s * 0.64, s * 0.34
    draw.rectangle([bx, by, bx + bw, by + bh], fill=WHITE, outline=INK,
                   width=3)
    draw.polygon([(bx - s * 0.04, by), (bx + bw / 2, by - s * 0.10),
                  (bx + bw + s * 0.04, by)], fill=RED)
    draw.rectangle([bx + bw * 0.42, by + bh * 0.45, bx + bw * 0.58,
                    by + bh], fill=NAVY)
    for wx in (0.14, 0.68):
        draw.rectangle([bx + bw * wx, by + bh * 0.18, bx + bw * (wx + 0.16),
                        by + bh * 0.42], fill=SEA)
    # debris + smoke
    for dx, dy in ((0.12, 0.50), (0.86, 0.46), (0.78, 0.62)):
        draw.ellipse([x + s * dx - 3, y + s * dy - 3, x + s * dx + 3,
                      y + s * dy + 3], fill=INK)
    for sx, sy, sr in ((0.30, 0.44, 0.07), (0.70, 0.46, 0.06)):
        draw.ellipse([x + s * (sx - sr), y + s * (sy - sr),
                      x + s * (sx + sr), y + s * (sy + sr)], fill=GREY)


def icon_drone(draw, x, y, s):
    """Quadcopter drone over fields, inside a s x s box."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    draw.rectangle([x, y + s * 0.72, x + s, y + s], fill=(120, 160, 90))
    cx, cy = x + s * 0.50, y + s * 0.44
    # arms
    draw.line([(x + s * 0.22, y + s * 0.30), (x + s * 0.78, y + s * 0.58)],
              fill=INK, width=5)
    draw.line([(x + s * 0.78, y + s * 0.30), (x + s * 0.22, y + s * 0.58)],
              fill=INK, width=5)
    # rotors
    for rx, ry in ((0.22, 0.30), (0.78, 0.30), (0.22, 0.58), (0.78, 0.58)):
        draw.line([(x + s * (rx - 0.13), y + s * ry),
                   (x + s * (rx + 0.13), y + s * ry)], fill=INK, width=4)
    # body + camera
    draw.rounded_rectangle([cx - s * 0.13, cy - s * 0.09, cx + s * 0.13,
                            cy + s * 0.09], radius=8, fill=NAVY)
    draw.ellipse([cx - s * 0.05, cy + s * 0.01, cx + s * 0.05, cy + s * 0.11],
                 fill=RED)
    # motion lines
    for i, my in enumerate((0.16, 0.22)):
        draw.line([(x + s * 0.08, y + s * my), (x + s * (0.20 + i * 0.06),
                  y + s * my)], fill=GREY, width=3)


def icon_missile(draw, x, y, s):
    """Cruise missile met by an interceptor burst, inside a s x s box."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    # ground line
    draw.rectangle([x, y + s * 0.84, x + s, y + s], fill=SEA_DARK)
    # missile body, diagonal
    draw.polygon([(x + s * 0.20, y + s * 0.52), (x + s * 0.62, y + s * 0.22),
                  (x + s * 0.70, y + s * 0.30), (x + s * 0.28, y + s * 0.60)],
                 fill=(200, 200, 195), outline=INK)
    draw.polygon([(x + s * 0.62, y + s * 0.22), (x + s * 0.74, y + s * 0.20),
                  (x + s * 0.70, y + s * 0.30)], fill=RED)
    draw.polygon([(x + s * 0.20, y + s * 0.52), (x + s * 0.28, y + s * 0.60),
                  (x + s * 0.16, y + s * 0.62)], fill=NAVY)
    # interceptor burst
    cx, cy = x + s * 0.78, y + s * 0.42
    import math
    pts = []
    for i in range(12):
        ang = math.pi * i / 6
        r = s * (0.16 if i % 2 == 0 else 0.08)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=SUN, outline=RED)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)


def icon_ballot(draw, x, y, s):
    """Ballot box with a ballot and check mark, inside a s x s box."""
    draw.rectangle([x + s * 0.14, y + s * 0.48, x + s * 0.86, y + s * 0.90],
                   fill=NAVY)
    draw.rectangle([x + s * 0.08, y + s * 0.40, x + s * 0.92, y + s * 0.50],
                   fill=RED)
    draw.rectangle([x + s * 0.44, y + s * 0.40, x + s * 0.56, y + s * 0.50],
                   fill=INK)
    draw.polygon([(x + s * 0.34, y + s * 0.36), (x + s * 0.44, y + s * 0.10),
                  (x + s * 0.68, y + s * 0.16), (x + s * 0.58, y + s * 0.42)],
                 fill=WHITE, outline=INK)
    draw.line([(x + s * 0.42, y + s * 0.62), (x + s * 0.52, y + s * 0.74),
               (x + s * 0.74, y + s * 0.52)], fill=SUN, width=6)


def icon_parliament(draw, x, y, s):
    """Parliament house with columns, inside a s x s box."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    # dome
    draw.pieslice([x + s * 0.32, y + s * 0.08, x + s * 0.68, y + s * 0.44],
                  180, 360, fill=NAVY)
    draw.rectangle([x + s * 0.46, y + s * 0.04, x + s * 0.54, y + s * 0.14],
                   fill=SUN)
    # pediment + columns
    draw.polygon([(x + s * 0.10, y + s * 0.44), (x + s * 0.50, y + s * 0.30),
                  (x + s * 0.90, y + s * 0.44)], fill=RED)
    for i in range(4):
        cx = x + s * (0.20 + i * 0.20)
        draw.rectangle([cx - s * 0.045, y + s * 0.48, cx + s * 0.045,
                        y + s * 0.82], fill=WHITE, outline=INK, width=2)
    draw.rectangle([x + s * 0.10, y + s * 0.84, x + s * 0.90, y + s * 0.92],
                   fill=NAVY)
    # flag
    draw.line([(x + s * 0.50, y + s * 0.04), (x + s * 0.50, y - s * 0.02)],
              fill=INK, width=3)


def icon_euro(draw, x, y, s):
    """Euro coin over a rising chart, inside a s x s box."""
    draw.rectangle([x, y, x + s, y + s], fill=SKY)
    # chart bars
    for i, bh in enumerate((0.20, 0.34, 0.48)):
        draw.rectangle([x + s * (0.12 + i * 0.16), y + s * (0.86 - bh),
                        x + s * (0.24 + i * 0.16), y + s * 0.86],
                       fill=SEA)
    # coin
    cx, cy, r = x + s * 0.68, y + s * 0.42, s * 0.26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN, outline=INK,
                 width=3)
    draw.text((cx - r * 0.52, cy - r * 0.55), "€", font=font(FONTB, int(s * 0.42)),
              fill=NAVY)


# ---------------------------------------------------------------- page

def draw_panel(draw, x, y, w, h, kicker, headline, deck, icon, tint=TINT):
    """One story panel: icon strip on top, then kicker, headline, deck.

    Content is kept inside the border: headline at most 2 lines, deck at
    most 2 lines, anything longer is cut rather than spilling over.
    """
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    strip = 64
    draw.rectangle([x + 2, y + 2, x + w - 2, y + strip], fill=tint)
    icon(draw, x + (w - 56) // 2, y + 4, 56)
    ty = y + strip + 8
    pad = 12
    draw.text((x + pad, ty), kicker, font=font(FONTB, 15), fill=RED)
    ty += 21
    ty = text_block(draw, x + pad, ty, headline, font(FONTB, 23),
                    w - 2 * pad, leading=26)
    lines = wrap(draw, deck, font(FONT, 17), w - 2 * pad)[:2]
    for line in lines:
        if ty + 20 > y + h - 6:
            break
        draw.text((x + pad, ty), line, font=font(FONT, 17), fill=INK)
        ty += 20


def draw_numbers(draw, x, y, w, h):
    """'The day in numbers' panel."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + 58], fill=NAVY)
    centered(draw, x + w / 2, y + 14, "THE DAY IN NUMBERS", font(FONTB, 17),
             fill=WHITE)
    rows = [
        ("7", "pupils killed, Kunar"),
        ("1,246", "drones claimed downed"),
        ("33", "warplanes near Taiwan"),
        ("$91", "Brent crude a barrel"),
    ]
    ry = y + 70
    for num, label in rows:
        draw.text((x + 12, ry), num, font=font(FONTB, 20), fill=RED)
        draw.text((x + 118, ry + 3), label, font=font(FONT, 14), fill=INK)
        ry += 32


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- masthead
    centered(draw, W / 2, 26, "THE WORLD IN ONE PAGE", font(FONTB, 56))
    rule(draw, M, 100, CW, width=3)
    rule(draw, M, 106, CW, width=1)
    centered(draw, W / 2, 114, "SATURDAY, 28 NOVEMBER 2026",
             font(FONTB, 32), fill=RED)
    centered(draw, W / 2, 150, "THE DAY'S WORLD NEWS — IN ONE IMAGE",
             font(FONT, 19), fill=GREY)

    # ---- lead story: Kunar school blast
    lx, ly, lw, lh = M, 186, CW, 268
    draw.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    tx = lx + 16
    draw.text((tx, ly + 12), "AFGHANISTAN  ·  THE LEAD STORY",
              font=font(FONTB, 19), fill=RED)
    ty = text_block(draw, tx, ly + 42,
                    "BLAST BESIDE SCHOOL KILLS 7 PUPILS",
                    font(FONTB, 40), 540, leading=46)
    text_block(draw, tx, ty + 8,
               "A mining explosives depot blows up beside a middle school "
               "in Asadabad, Kunar; up to 99 hurt as officials probe it.",
               font(FONT, 23), 540, leading=28)
    # illustration, right of the lead text
    ix, iy, iw, ih = lx + 580, ly + 12, lw - 596, lh - 24
    icon_blast(draw, ix, iy, min(iw, ih))
    draw.rectangle([ix, iy + ih - 34, ix + iw, iy + ih], fill=RED)
    centered(draw, ix + iw / 2, iy + ih - 28, "7 DEAD, UP TO 99 HURT",
             font(FONTB, 17), fill=WHITE)

    # ---- section divider
    draw.text((M, 470), "MORE OF THE DAY", font=font(FONTB, 18), fill=NAVY)
    rule(draw, M + 170, 480, CW - 170, width=1)

    # ---- grid: 3 columns x 2 rows
    gap = 16
    colw = (CW - 2 * gap) // 3
    rowh = 196
    gx, gy = M, 492
    panels = [
        ("UKRAINE", "RUSSIA CLAIMS 1,246 DRONES DOWNED",
         "Record overnight claim; Kyiv offers a Black Sea ceasefire.",
         icon_drone),
        ("MIDDLE EAST", "HOUTHI MISSILE DOWNED",
         "Intercepted over Riyadh; third weapon type in 72 hours.",
         icon_missile),
        ("TAIWAN", "TAIWAN VOTES AS CHINA CIRCLES",
         "Local polls and a nuclear vote; 33 warplanes, 8 warships.",
         icon_ballot),
        ("AUSTRALIA", "VICTORIA SWEEPS LABOR OUT",
         "Liberals win in a landslide; Jess Wilson first woman premier.",
         icon_parliament),
        ("GERMANY", "BERLIN PASSES €556BN BUDGET",
         "Record borrowing; €12bn set aside for Ukraine.",
         icon_euro),
    ]
    for i, (kicker, headline, deck, icon) in enumerate(panels):
        px = gx + (i % 3) * (colw + gap)
        py = gy + (i // 3) * (rowh + gap)
        draw_panel(draw, px, py, colw, rowh, kicker, headline, deck, icon)
    draw_numbers(draw, gx + 2 * (colw + gap), gy + rowh + gap, colw, rowh)

    # ---- footer
    rule(draw, M, 918, CW, width=2)
    text_block(draw, M, 930,
               "ALSO: Spain votes Sunday in a snap election · Gaza strike "
               "kills 2 MSF staff · Peru helicopter crash kills 8 · Uganda "
               "begins first Ebola mRNA vaccine trial · Kenya: Mackenzie "
               "convicted over 123 more Shakahola deaths",
               font(FONT, 17), CW, leading=22)
    centered(draw, W / 2, 992,
             "Drawn from reports of Saturday 28 November 2026",
             font(FONT, 14), fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    return img


if __name__ == "__main__":
    build()
    print("wrote entry.png")
