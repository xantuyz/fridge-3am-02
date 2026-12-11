#!/usr/bin/env python3
"""Render entry.png for 'One Image: The Fridge at 3 A.M.' -- v2.

Scene: "Club Fridge" -- at 3 a.m. the fridge is not asleep. Its bulb is a
disco ball, and the food is dancing: the milk grooves with both arms up, the
pickle jar wears sunglasses, the egg bobs in headphones, the carrot leans
into the beat, the cheese wears a party hat, and the yogurt has already
passed out on the bottom shelf. The wall clock reads 3:00.

Drawn with Pillow only; fully deterministic (no randomness, no network).
Output: 1024x1024 RGB PNG, well under the 1 MiB gate cap.
"""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
OUT = os.environ.get(
    "ENTRY_OUT",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"),
)


def vertical_gradient(size, top, bottom):
    """Top-to-bottom colour blend, built pixel row by pixel row."""
    img = Image.new("RGB", size)
    px = img.load()
    h = size[1]
    for y in range(h):
        t = y / max(1, h - 1)
        row = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(size[0]):
            px[x, y] = row
    return img


def radial_glow(center, radius, rgb, steps=40):
    """Soft round glow: stacked translucent discs, fading outwards."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    for i in range(steps, 0, -1):
        r = radius * i / steps
        alpha = int(140 * (1 - i / steps) ** 2) + 5
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb + (alpha,))
    return layer


def happy_face(d, cx, cy, eye_dx, eye_dy, mouth_w):
    """Two dot eyes with glints plus a wide open smile."""
    for s in (-1, 1):
        ex = cx + s * eye_dx
        ey = cy - eye_dy
        d.ellipse([ex - 7, ey - 9, ex + 7, ey + 9], fill=(30, 26, 32))
        d.ellipse([ex - 2, ey - 6, ex + 3, ey - 1], fill=(255, 255, 255))
    # smile: lower half of an ellipse outline
    d.arc([cx - mouth_w, cy + eye_dy - 2, cx + mouth_w, cy + eye_dy + 24],
          start=15, end=165, fill=(30, 26, 32), width=4)


def disco_ball(img, cx, cy, r):
    """Mirrored ball: checker facets clipped to a circle, plus sparkles."""
    cell = 22
    x0, y0 = cx - r, cy - r
    tile = Image.new("RGB", (2 * r, 2 * r), (20, 26, 44))
    td = ImageDraw.Draw(tile)
    for row in range(0, 2 * r, cell):
        for col in range(0, 2 * r, cell):
            light = (row // cell + col // cell) % 2 == 0
            td.rectangle([col, row, col + cell - 2, row + cell - 2],
                         fill=(226, 232, 244) if light else (120, 132, 158))
    mask = Image.new("L", (2 * r, 2 * r), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, 2 * r, 2 * r], fill=255)
    img.paste(tile, (x0, y0), mask)
    d = ImageDraw.Draw(img)
    d.ellipse([x0, y0, x0 + 2 * r, y0 + 2 * r], outline=(240, 244, 252), width=4)
    # sheen, top-left
    d.ellipse([cx - r + 14, cy - r + 10, cx - r + 52, cy - r + 40],
              fill=(255, 255, 255))
    # four-point sparkles
    for sx, sy, s in ((cx - 34, cy + 6, 12), (cx + 38, cy - 26, 9),
                      (cx + 10, cy + 40, 8)):
        d.polygon([(sx, sy - s), (sx + 3, sy - 3), (sx + s, sy),
                   (sx + 3, sy + 3), (sx, sy + s), (sx - 3, sy + 3),
                   (sx - s, sy), (sx - 3, sy - 3)], fill=(255, 255, 255))


def music_note(d, x, y, s, color):
    """Tiny quaver: filled head, stem, flag."""
    d.ellipse([x, y, x + int(0.55 * s), y + int(0.4 * s)], fill=color)
    d.line([(x + int(0.55 * s), y + int(0.2 * s)),
            (x + int(0.55 * s), y - s)], fill=color, width=4)
    d.polygon([(x + int(0.55 * s), y - s), (x + int(1.05 * s), y - int(0.7 * s)),
               (x + int(0.55 * s), y - int(0.45 * s))], fill=color)


def main():
    img = vertical_gradient((W, H), (7, 12, 30), (18, 30, 62))
    d = ImageDraw.Draw(img)

    # ---- fridge shell: dark door edges, ceiling, back panel ---------------
    d.rectangle([0, 0, 64, H], fill=(4, 8, 18))
    d.rectangle([W - 64, 0, W, H], fill=(4, 8, 18))
    d.rectangle([64, 0, W - 64, 58], fill=(6, 11, 24))
    d.rectangle([78, 72, W - 78, H - 40], fill=(14, 24, 48))
    # shelf bars
    for y in (330, 700, 884):
        d.rectangle([78, y, W - 78, y + 16], fill=(9, 16, 34))
        d.rectangle([78, y, W - 78, y + 3], fill=(36, 54, 90))

    # ---- disco ball on the ceiling, centre ---------------------------------
    d.rectangle([502, 58, 522, 78], fill=(54, 58, 68))     # socket
    d.rectangle([508, 78, 516, 96], fill=(120, 124, 134))  # short stem
    disco_ball(img, 512, 172, 74)
    d = ImageDraw.Draw(img)

    # ---- light cone + coloured beams from the ball --------------------------
    cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(470, 240), (554, 240), (700, 700), (324, 700)],
               fill=(255, 240, 200, 34))
    cd.polygon([(486, 240), (512, 240), (420, 700), (330, 700)],
               fill=(255, 110, 200, 26))
    cd.polygon([(512, 240), (540, 240), (690, 700), (600, 700)],
               fill=(90, 220, 255, 26))
    img.paste(cone, (0, 0), cone)
    d = ImageDraw.Draw(img)

    # ---- coloured light spots scattered on the back panel -------------------
    spots = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(spots)
    for (sx, sy, sr, col, al) in (
            (200, 260, 26, (255, 110, 200), 90), (820, 300, 30, (90, 220, 255), 90),
            (700, 430, 22, (255, 220, 90), 80), (300, 480, 20, (140, 255, 160), 80),
            (880, 540, 24, (255, 110, 200), 80), (150, 600, 18, (255, 220, 90), 80),
            (640, 250, 16, (90, 220, 255), 80), (920, 380, 18, (140, 255, 160), 70)):
        sd.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col + (al,))
    img.paste(spots, (0, 0), spots)
    d = ImageDraw.Draw(img)

    # ---- wall clock, 3:00, upper right --------------------------------------
    cx, cy, r = 848, 168, 54
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(214, 222, 236))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 98, 116), width=4)
    for k in range(12):
        a = math.radians(k * 30)
        x1 = cx + (r - 8) * math.sin(a)
        y1 = cy - (r - 8) * math.cos(a)
        x2 = cx + (r - 16) * math.sin(a)
        y2 = cy - (r - 16) * math.cos(a)
        d.line([(x1, y1), (x2, y2)], fill=(60, 66, 80), width=3)
    d.line([(cx, cy), (cx + 26, cy)], fill=(30, 32, 40), width=6)   # to 3
    d.line([(cx, cy), (cx, cy - 36)], fill=(30, 32, 40), width=5)  # to 12
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(30, 32, 40))

    # ---- music notes floating under the ball ---------------------------------
    music_note(d, 380, 300, 46, (255, 220, 90))
    music_note(d, 610, 268, 38, (255, 110, 200))
    music_note(d, 660, 340, 30, (90, 220, 255))

    # ---- warm glow behind the dancers ----------------------------------------
    img.paste(radial_glow((512, 560), 420, (255, 214, 140)), (0, 0),
              radial_glow((512, 560), 420, (255, 214, 140)))
    d = ImageDraw.Draw(img)

    # ---- the dancers, middle shelf, baseline y = 700 ------------------------
    # 1. Milk carton, leaning into the beat, both arms up, bowtie on
    d.polygon([(178, 700), (190, 520), (210, 478), (282, 478), (300, 520),
               (300, 700)], fill=(244, 247, 251))
    d.polygon([(210, 478), (282, 478), (300, 520), (190, 520)],
              fill=(226, 234, 244))
    d.rectangle([234, 462, 254, 480], fill=(58, 110, 196))  # cap
    d.line([(196, 560), (158, 500)], fill=(244, 247, 251), width=10)
    d.line([(292, 560), (330, 500)], fill=(244, 247, 251), width=10)
    d.ellipse([150, 490, 166, 506], fill=(244, 247, 251))
    d.ellipse([322, 490, 338, 506], fill=(244, 247, 251))
    d.polygon([(232, 628), (214, 618), (214, 638)], fill=(196, 52, 52))  # bowtie L
    d.polygon([(232, 628), (250, 618), (250, 638)], fill=(196, 52, 52))  # bowtie R
    d.ellipse([228, 624, 236, 632], fill=(160, 40, 40))
    d.rectangle([178, 686, 300, 700], fill=(214, 224, 236))
    happy_face(d, 244, 545, 26, 12, 16)

    # 2. Pickle jar in sunglasses, one arm up
    d.rounded_rectangle([336, 566, 434, 700], radius=18, fill=(188, 214, 170))
    d.rounded_rectangle([336, 566, 434, 700], radius=18,
                        outline=(120, 150, 104), width=3)
    d.rectangle([342, 546, 428, 570], fill=(150, 152, 158))  # lid
    for (px, py) in ((362, 648), (398, 630), (410, 670)):
        d.ellipse([px - 14, py - 20, px + 14, py + 20], fill=(110, 158, 66))
        d.ellipse([px - 6, py - 8, px + 6, py + 8], fill=(140, 186, 92))
    d.line([(428, 600), (462, 540)], fill=(188, 214, 170), width=10)  # raised arm
    d.ellipse([454, 530, 470, 546], fill=(188, 214, 170))
    # sunglasses
    d.rounded_rectangle([348, 596, 422, 622], radius=8, fill=(24, 22, 28))
    d.ellipse([356, 600, 368, 612], fill=(255, 255, 255))
    d.arc([372, 626, 398, 646], start=15, end=165, fill=(30, 26, 32), width=4)

    # 3. Egg in headphones, bobbing (drawn a touch higher than the shelf)
    d.ellipse([448, 606, 508, 690], fill=(251, 247, 238))
    d.arc([442, 580, 514, 660], start=180, end=360, fill=(40, 40, 48), width=8)
    d.rounded_rectangle([436, 622, 452, 652], radius=6, fill=(40, 40, 48))
    d.rounded_rectangle([502, 622, 518, 652], radius=6, fill=(40, 40, 48))
    d.ellipse([462, 636, 472, 646], fill=(30, 26, 32))
    d.ellipse([484, 636, 494, 646], fill=(30, 26, 32))
    d.arc([466, 652, 492, 670], start=15, end=165, fill=(30, 26, 32), width=4)

    # 4. Carrot leaning in, green top as hair
    d.polygon([(586, 700), (600, 600), (636, 584), (672, 596), (686, 700)],
              fill=(232, 134, 46))
    d.polygon([(636, 584), (672, 596), (686, 700), (660, 700), (652, 610)],
              fill=(214, 116, 32))
    for (lx, ly) in ((636, 560), (654, 552), (668, 564)):
        d.line([(652, 588), (lx + 10, ly - 14)], fill=(96, 158, 74), width=6)
    happy_face(d, 640, 640, 18, 10, 13)

    # 5. Cheese wedge in a party hat, arm up
    d.polygon([(748, 700), (748, 618), (858, 700)], fill=(242, 194, 48))
    d.polygon([(748, 618), (858, 700), (858, 676)], fill=(226, 172, 32))
    for (hx, hy, hr) in ((788, 668, 9), (816, 684, 7), (772, 690, 6)):
        d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(214, 160, 28))
    d.line([(748, 640), (716, 586)], fill=(242, 194, 48), width=10)
    d.ellipse([708, 576, 724, 592], fill=(242, 194, 48))
    d.polygon([(790, 618), (812, 560), (834, 618)], fill=(255, 110, 200))  # hat
    d.ellipse([806, 550, 818, 562], fill=(255, 220, 90))  # pompom
    happy_face(d, 800, 656, 16, 8, 11)

    # ---- bottom shelf: the yogurt has passed out ----------------------------
    # tub tipped on its side, lid off beside it, spoon dropped
    d.rounded_rectangle([786, 836, 896, 884], radius=12, fill=(244, 247, 251))
    d.rounded_rectangle([786, 836, 896, 884], radius=12,
                        outline=(150, 164, 180), width=3)
    d.rectangle([786, 836, 800, 884], fill=(128, 84, 196))  # lid end
    d.ellipse([820, 850, 828, 858], fill=(30, 26, 32))  # sleepy eye
    d.ellipse([848, 850, 856, 858], fill=(30, 26, 32))
    d.arc([826, 862, 850, 876], start=15, end=165, fill=(30, 26, 32), width=3)
    d.ellipse([906, 862, 936, 876], fill=(180, 190, 202))  # lid, off to the side
    d.line([(760, 884), (742, 862)], fill=(200, 204, 212), width=5)  # spoon
    d.ellipse([736, 852, 748, 864], fill=(200, 204, 212))

    # ---- dance-floor reflection pool -----------------------------------------
    pool = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pool)
    pd.ellipse([400, 688, 624, 716], fill=(255, 214, 140, 55))
    pd.ellipse([180, 692, 300, 712], fill=(255, 110, 200, 40))
    pd.ellipse([720, 692, 850, 712], fill=(90, 220, 255, 40))
    img.paste(pool, (0, 0), pool)
    d = ImageDraw.Draw(img)

    # ---- vignette: darken the corners ----------------------------------------
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, H], outline=(0, 0, 0, 150), width=90)
    img.paste(vig, (0, 0), vig)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
