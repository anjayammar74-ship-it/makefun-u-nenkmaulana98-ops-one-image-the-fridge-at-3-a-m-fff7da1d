#!/usr/bin/env python3
"""Render the T-101 entry image: the inside of a fridge at 3 a.m.

One frame, one joke: the leftovers are holding a secret meeting around a
tiny table on the middle shelf (a pizza slice chairs it, presenting a pie
chart on a little easel), the milk carton stands guard by the door with a
flashlight, and up top the cake — one big slice already eaten — wears
sunglasses and a fake moustache, pretending it was never touched.

Run:  python3 paint.py   (writes OUTPUT.png next to this file)
Deterministic: fixed layout, no randomness, no timestamps in the PNG.
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
OUT = os.path.join(HERE, "OUTPUT.png")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---- palette -----------------------------------------------------------
INK = (28, 22, 32)          # outlines / faces
WALL_TOP = (31, 38, 70)
WALL_BOT = (12, 16, 36)
PANEL = (38, 47, 86)
BULB = (255, 224, 138)
GLOW = (255, 214, 130)
SHELF = (205, 224, 255)
WOOD = (138, 90, 43)
WOOD_DK = (104, 66, 30)
PIZZA = (244, 178, 66)
PIZZA_CRUST = (196, 116, 44)
PEPPERONI = (178, 52, 44)
BROCCOLI = (66, 168, 92)
BROCCOLI_DK = (42, 128, 66)
CARROT = (240, 122, 44)
EGG_WHITE = (250, 247, 238)
YOLK = (250, 196, 64)
MILK = (246, 248, 252)
MILK_BLUE = (64, 110, 190)
CAKE_PINK = (247, 168, 196)
CAKE_CREAM = (255, 240, 226)
SPONGE = (248, 214, 160)
PICKLE = (110, 168, 72)
JAR_GLASS = (170, 205, 150)


def font(size):
    try:
        return ImageFont.truetype(FONT_BOLD, size)
    except OSError:
        return ImageFont.load_default()


def eyes(d, cx, cy, dx, r=5, color=INK):
    d.ellipse([cx - dx - r, cy - r, cx - dx + r, cy + r], fill=color)
    d.ellipse([cx + dx - r, cy - r, cx + dx + r, cy + r], fill=color)


def smile(d, cx, cy, w, color=INK, width=4):
    d.arc([cx - w, cy - w // 2, cx + w, cy + w // 2], 20, 160, fill=color, width=width)


def frown(d, cx, cy, w, color=INK, width=4):
    d.arc([cx - w, cy, cx + w, cy + w], 200, 340, fill=color, width=width)


def o_mouth(d, cx, cy, r=7, color=INK):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


# ---- scene -------------------------------------------------------------
img = Image.new("RGB", (W, H), WALL_BOT)
d = ImageDraw.Draw(img)

# back-wall vertical gradient
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# back panel (the fridge's rear wall, slightly lighter)
d.rounded_rectangle([64, 28, 960, 1000], radius=18, fill=PANEL)
# panel shading: darker at the very bottom
d.rectangle([64, 900, 960, 1000], fill=(30, 38, 70))

# side walls + door edge on the right
d.rectangle([0, 0, 64, H], fill=(16, 21, 44))
d.rectangle([960, 0, 1024, H], fill=(13, 17, 36))
d.rectangle([992, 0, 1024, H], fill=(9, 12, 26))
for x in (998, 1010):
    d.line([(x, 0), (x, H)], fill=(40, 48, 80), width=3)

# condensation droplets on the back wall (fixed positions)
for (x, y, r) in [(140, 180, 4), (880, 150, 3), (920, 480, 4), (110, 560, 3),
                  (900, 640, 3), (150, 820, 4), (880, 860, 3), (700, 120, 3)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(150, 175, 220))

# ---- translucent overlay: bulb glow + light cone -----------------------
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
# light cone from the bulb
od.polygon([(468, 96), (556, 96), (800, 980), (224, 980)], fill=GLOW + (16,))
# bulb halo: one soft disc, blurred smooth (no rings)
od.ellipse([512 - 110, 78 - 110, 512 + 110, 78 + 110], fill=GLOW + (70,))
ov = ov.filter(ImageFilter.GaussianBlur(45))
img = Image.alpha_composite(img.convert("RGBA"), ov)
d = ImageDraw.Draw(img)

# ---- bulb + socket ------------------------------------------------------
d.rectangle([494, 34, 530, 58], fill=(90, 86, 92))
d.rectangle([498, 28, 526, 36], fill=(70, 66, 72))
d.ellipse([488, 54, 536, 102], fill=(255, 246, 214))
d.ellipse([496, 62, 528, 94], fill=(255, 238, 170))

# ---- little clock on the wall: 3:00 -------------------------------------
d.rounded_rectangle([96, 52, 216, 104], radius=10, fill=(8, 12, 24),
                    outline=(58, 74, 120), width=3)
f_clock = font(34)
d.text((156, 78), "3:00", font=f_clock, fill=(125, 255, 154), anchor="mm")

# ---- glass shelves -------------------------------------------------------
for sy in (400, 720):
    d.rectangle([64, sy - 6, 960, sy + 6], fill=(190, 212, 245))
    d.rectangle([64, sy - 6, 960, sy - 2], fill=(228, 240, 255))
    d.line([(64, sy + 6), (960, sy + 6)], fill=(120, 140, 180), width=2)

# =====================================================================
# TOP SHELF — the cake pretending it was never touched + pickle jar
# =====================================================================
# plate under the cake
d.ellipse([196, 378, 404, 402], fill=(226, 232, 244))
d.ellipse([210, 380, 390, 396], fill=(240, 244, 252))

# cake body (round, pink frosting, cream layers)
d.ellipse([214, 296, 386, 392], fill=CAKE_PINK)
d.ellipse([214, 296, 386, 340], fill=(250, 190, 212))  # frosting top
d.rectangle([214, 340, 386, 356], fill=CAKE_CREAM)
d.rectangle([214, 368, 386, 380], fill=CAKE_CREAM)
# frosting drips (kept left of the missing wedge)
for (x, w, h) in [(232, 16, 22), (262, 14, 30), (292, 16, 20)]:
    d.rounded_rectangle([x, 330, x + w, 330 + h], radius=7, fill=(250, 190, 212))
# cherry on top
d.ellipse([272, 276, 298, 300], fill=(214, 48, 64))
d.ellipse([276, 280, 284, 288], fill=(255, 120, 130))

# the missing slice: a triangular wedge cut out of the cake's top-right,
# showing the sponge inside — the "never touched" lie, exposed
d.polygon([(332, 300), (386, 344), (300, 344)], fill=SPONGE)
d.polygon([(332, 300), (386, 344), (300, 344)], outline=(214, 160, 110), width=3)
for (x, y) in [(344, 322), (360, 336), (330, 334), (352, 318)]:
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(190, 120, 70))
d.line([(332, 300), (300, 344)], fill=(255, 240, 226), width=4)

# the cake's disguise: black sunglasses + fake moustache (face shifted
# left, onto the pink that is still there)
d.rounded_rectangle([228, 316, 266, 340], radius=8, fill=(20, 18, 24))
d.rounded_rectangle([282, 316, 320, 340], radius=8, fill=(20, 18, 24))
d.rectangle([266, 324, 282, 330], fill=(20, 18, 24))
d.line([(240, 320), (254, 336)], fill=(120, 120, 130), width=2)
d.line([(294, 320), (308, 336)], fill=(120, 120, 130), width=2)
d.ellipse([248, 358, 274, 372], fill=(30, 24, 28))
d.ellipse([274, 358, 300, 372], fill=(30, 24, 28))
d.polygon([(274, 356), (267, 368), (274, 364), (281, 368)], fill=(30, 24, 28))

# evidence: empty plate + fork + crumbs where the slice went
d.ellipse([420, 382, 500, 400], fill=(226, 232, 244))
d.line([(452, 360), (478, 396)], fill=(180, 186, 200), width=5)
d.line([(446, 362), (458, 356)], fill=(180, 186, 200), width=4)
d.line([(456, 360), (468, 354)], fill=(180, 186, 200), width=4)
for (x, y) in [(410, 392), (424, 396), (506, 390), (392, 396)]:
    d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=SPONGE)

# pickle jar (one pickle peeking out, watching the meeting)
d.rounded_rectangle([668, 252, 812, 394], radius=16, fill=(150, 190, 130))
d.rounded_rectangle([676, 262, 804, 386], radius=12, fill=(126, 168, 104))
d.rectangle([676, 300, 804, 386], fill=(104, 146, 84))
# pickles inside
for (x, top, h) in [(690, 300, 84), (726, 292, 92), (762, 302, 82)]:
    d.rounded_rectangle([x, top, x + 28, top + h], radius=14, fill=PICKLE)
    d.ellipse([x + 8, top + 18, x + 14, top + 24], fill=(80, 130, 50))
    d.ellipse([x + 14, top + 52, x + 20, top + 58], fill=(80, 130, 50))
# the peeking pickle's face
eyes(d, 740, 312, 8, r=4)
smile(d, 740, 326, 8, width=3)
# jar lid
d.rounded_rectangle([662, 232, 818, 258], radius=8, fill=(196, 158, 64))
d.line([(676, 246), (804, 246)], fill=(160, 122, 40), width=3)
# jar highlight
d.rounded_rectangle([684, 268, 696, 380], radius=6, fill=(200, 225, 175))

# =====================================================================
# MIDDLE SHELF — the leftovers' secret meeting
# =====================================================================
# crate the pizza chairman stands on
d.rectangle([300, 668, 396, 714], fill=WOOD)
d.rectangle([300, 668, 396, 680], fill=WOOD_DK)
d.line([(300, 691), (396, 691)], fill=WOOD_DK, width=3)
d.line([(348, 668), (348, 714)], fill=WOOD_DK, width=3)

# pizza slice chairman (crust on top, tip down, balanced on the crate),
# pointing at the easel
d.polygon([(314, 600), (382, 600), (348, 668)], fill=PIZZA)
d.polygon([(314, 600), (382, 600), (348, 668)], outline=(200, 130, 40), width=3)
# crust band across the wide top edge, bulging up like a real slice
d.pieslice([308, 556, 388, 616], 180, 360, fill=PIZZA_CRUST)
d.rectangle([314, 588, 382, 602], fill=PIZZA_CRUST)
for (x, y) in [(334, 652), (362, 652)]:
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=PEPPERONI)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(150, 40, 34))
# pizza face: wide excited eyes, open mouth mid-speech
eyes(d, 348, 620, 11, r=5)
o_mouth(d, 348, 636, r=7)
# pointing arm toward the easel
d.line([(380, 626), (428, 604)], fill=INK, width=5)
d.ellipse([424, 598, 436, 610], fill=INK)

# round meeting table (jar-lid top on a pedestal)
d.ellipse([400, 586, 632, 622], fill=WOOD)
d.ellipse([408, 588, 624, 612], fill=(168, 116, 62))
d.rectangle([508, 620, 524, 714], fill=WOOD_DK)
d.ellipse([478, 700, 554, 716], fill=WOOD_DK)
# a tiny notepad on the table
d.polygon([(470, 596), (520, 592), (528, 606), (478, 610)], fill=(245, 242, 230))
d.line([(480, 600), (512, 597)], fill=(120, 120, 130), width=2)
d.line([(482, 605), (508, 603)], fill=(120, 120, 130), width=2)

# broccoli, seated left of the table
d.ellipse([428, 690, 472, 714], fill=(120, 90, 60))  # stool (bottle cap)
d.rectangle([436, 640, 464, 694], fill=(140, 190, 90))  # stem
d.ellipse([424, 606, 448, 630], fill=BROCCOLI)
d.ellipse([444, 596, 474, 626], fill=BROCCOLI)
d.ellipse([462, 608, 486, 632], fill=BROCCOLI)
d.ellipse([434, 622, 476, 642], fill=BROCCOLI_DK)
eyes(d, 450, 662, 8, r=4)
smile(d, 450, 674, 8, width=3)

# egg, seated front-centre (in front of the table)
d.ellipse([492, 696, 540, 714], fill=(120, 90, 60))  # stool
d.ellipse([488, 640, 544, 700], fill=EGG_WHITE, outline=(200, 196, 186), width=2)
d.ellipse([506, 656, 526, 676], fill=YOLK)  # yolk showing through? no: blush
d.ellipse([506, 656, 526, 676], fill=(250, 200, 120))
eyes(d, 516, 668, 9, r=4)
smile(d, 516, 680, 8, width=3)
d.ellipse([498, 676, 506, 682], fill=(250, 170, 170))
d.ellipse([526, 676, 534, 682], fill=(250, 170, 170))

# carrot, seated right of the table
d.ellipse([560, 690, 604, 714], fill=(120, 90, 60))  # stool
d.polygon([(582, 700), (562, 636), (602, 636)], fill=CARROT)
d.polygon([(582, 700), (562, 636), (602, 636)], outline=(200, 90, 30), width=2)
d.line([(572, 656), (592, 656)], fill=(200, 90, 30), width=2)
d.line([(576, 672), (588, 672)], fill=(200, 90, 30), width=2)
for (dx, dy) in [(-8, -14), (0, -20), (8, -14)]:
    d.line([(582, 640), (582 + dx, 640 + dy)], fill=(70, 160, 80), width=5)
eyes(d, 582, 656, 8, r=4)
smile(d, 582, 668, 8, width=3)

# takeout box, seated far right of the meeting
d.polygon([(806, 714), (800, 650), (884, 650), (878, 714)], fill=(244, 242, 236))
d.polygon([(800, 650), (818, 626), (866, 626), (884, 650)], fill=(228, 224, 214))
d.line([(842, 626), (842, 650)], fill=(200, 196, 186), width=3)
d.ellipse([828, 668, 856, 696], fill=(214, 48, 64))  # red logo dot
eyes(d, 842, 682, 10, r=4)
smile(d, 842, 694, 8, width=3)
# chopstick sticking out
d.line([(872, 640), (896, 600)], fill=(150, 110, 60), width=5)

# easel with the pie chart (the chairman's visual aid)
d.line([(660, 714), (690, 540)], fill=WOOD_DK, width=6)
d.line([(760, 714), (730, 540)], fill=WOOD_DK, width=6)
d.line([(672, 640), (748, 640)], fill=WOOD_DK, width=5)
d.rectangle([652, 516, 768, 640], fill=(248, 246, 238), outline=(150, 140, 120), width=3)
# pie chart: three slices, no words
cx, cy, r = 710, 578, 40
d.pieslice([cx - r, cy - r, cx + r, cy + r], -90, 30, fill=(214, 60, 52))
d.pieslice([cx - r, cy - r, cx + r, cy + r], 30, 150, fill=(250, 196, 64))
d.pieslice([cx - r, cy - r, cx + r, cy + r], 150, 270, fill=(70, 160, 90))
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
d.line([(cx, cy), (cx + int(r * 0.86), cy - int(r * 0.5))], fill=INK, width=3)
d.line([(cx, cy), (cx - int(r * 0.5), cy + int(r * 0.86))], fill=INK, width=3)
d.line([(cx, cy), (cx, cy - r)], fill=INK, width=3)

# =====================================================================
# FRIDGE FLOOR — the milk standing guard + sleepers
# =====================================================================
# floor band
d.rectangle([64, 960, 960, 1000], fill=(22, 28, 56))

# yogurt cup, asleep (eyes shut, lid askew)
d.polygon([(196, 968), (200, 892), (276, 892), (280, 968)], fill=(240, 244, 252))
d.polygon([(196, 968), (200, 892), (276, 892), (280, 968)], outline=(180, 186, 200), width=2)
d.ellipse([192, 884, 284, 902], fill=(120, 180, 220))
d.ellipse([196, 886, 280, 898], fill=(90, 150, 200))
d.arc([218, 916, 234, 928], 0, 180, fill=INK, width=3)   # shut eye
d.arc([242, 916, 258, 928], 0, 180, fill=INK, width=3)   # shut eye
d.arc([228, 936, 248, 950], 20, 160, fill=INK, width=3)  # sleepy smile
d.ellipse([206, 930, 214, 938], fill=(250, 180, 180))
d.ellipse([262, 930, 270, 938], fill=(250, 180, 180))

# butter dish, asleep on the job
d.ellipse([428, 956, 560, 972], fill=(226, 232, 244))
d.rounded_rectangle([452, 916, 536, 958], radius=10, fill=(250, 214, 90))
d.rounded_rectangle([452, 916, 536, 930], radius=10, fill=(255, 232, 140))
d.arc([472, 930, 486, 940], 0, 180, fill=INK, width=3)
d.arc([502, 930, 516, 940], 0, 180, fill=INK, width=3)
d.arc([484, 942, 504, 954], 20, 160, fill=INK, width=3)

# ---- milk carton, standing guard by the door --------------------------
# flashlight beam first (behind the carton, translucent)
ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od2 = ImageDraw.Draw(ov2)
od2.polygon([(806, 884), (806, 902), (620, 952), (620, 916)], fill=(255, 240, 170, 70))
img = Image.alpha_composite(img.convert("RGBA"), ov2)
d = ImageDraw.Draw(img)

# carton body + gable top
d.polygon([(772, 968), (772, 830), (800, 792), (856, 792), (884, 830), (884, 968)],
          fill=MILK, outline=(170, 178, 200), width=3)
d.polygon([(800, 792), (828, 760), (856, 792)], fill=(232, 238, 248),
          outline=(170, 178, 200), width=3)
d.line([(800, 792), (856, 792)], fill=(170, 178, 200), width=3)
# blue band + cow spots (no words on the carton)
d.rectangle([772, 872, 884, 912], fill=MILK_BLUE)
d.ellipse([790, 836, 816, 858], fill=(40, 44, 60))
d.ellipse([836, 926, 866, 950], fill=(40, 44, 60))
d.ellipse([852, 840, 868, 856], fill=(40, 44, 60))
# guard helmet (red bottle cap)
d.pieslice([806, 742, 850, 786], 180, 360, fill=(200, 48, 48))
d.rectangle([806, 764, 850, 772], fill=(160, 32, 32))
# stern guard face: angled brows, flat mouth
d.polygon([(800, 812), (820, 818), (800, 822)], fill=INK)
d.polygon([(856, 812), (836, 818), (856, 822)], fill=INK)
eyes(d, 828, 828, 12, r=5)
d.line([(812, 852), (844, 852)], fill=INK, width=4)
# legs
d.rectangle([792, 968, 810, 982], fill=(60, 64, 80))
d.rectangle([846, 968, 864, 982], fill=(60, 64, 80))
# arm + flashlight pointing left
d.line([(776, 890), (748, 906)], fill=INK, width=6)
d.rectangle([724, 892, 752, 912], fill=(40, 42, 52))
d.ellipse([722, 894, 730, 910], fill=(255, 246, 200))

# ---- vignette: darken the corners a touch ------------------------------
ov3 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od3 = ImageDraw.Draw(ov3)
for (x0, y0, x1, y1, a) in [(0, 0, 90, 1024, 26), (934, 0, 1024, 1024, 26),
                            (0, 0, 1024, 46, 26), (0, 980, 1024, 1024, 30)]:
    od3.rectangle([x0, y0, x1, y1], fill=(6, 8, 20, a))
img = Image.alpha_composite(img.convert("RGBA"), ov3)

img.convert("RGB").save(OUT, format="PNG", optimize=True)
print("wrote", OUT)
