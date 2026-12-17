"""Draw the Night Shift Operator retro-futuristic mission patch (1024x1024)."""
import math
from PIL import Image, ImageDraw, ImageFont

S = 1024
NAVY = (10, 18, 48)
CREAM = (245, 230, 196)
ORANGE = (238, 108, 42)
TEAL = (28, 168, 164)
YELLOW = (250, 197, 66)
RED = (196, 48, 49)
INK = (16, 22, 44)

img = Image.new("RGB", (S, S), NAVY)
d = ImageDraw.Draw(img)

# subtle starfield outside the patch
stars = [(70, 90), (150, 40), (900, 70), (960, 180), (60, 880), (940, 900),
         (120, 960), (880, 960), (40, 470), (975, 520), (210, 70), (820, 45)]
for x, y in stars:
    d.polygon([(x, y - 14), (x + 4, y - 4), (x + 14, y), (x + 4, y + 4),
               (x, y + 14), (x - 4, y + 4), (x - 14, y), (x - 4, y - 4)], fill=CREAM)

# patch body: layered rings, stitched edge
d.ellipse([62, 62, 962, 962], fill=ORANGE)
d.ellipse([88, 88, 936, 936], fill=CREAM)
d.ellipse([118, 118, 906, 906], fill=NAVY)
for a in range(0, 360, 6):  # stitch dashes on the cream ring
    r1, r2 = 408, 392
    x1 = 512 + r1 * math.cos(math.radians(a)); y1 = 512 + r1 * math.sin(math.radians(a))
    x2 = 512 + r2 * math.cos(math.radians(a)); y2 = 512 + r2 * math.sin(math.radians(a))
    d.line([x1, y1, x2, y2], fill=RED, width=7)

# retro sun stripes behind the operator, clipped to inner circle
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).ellipse([118, 118, 906, 906], fill=255)
stripes = Image.new("RGB", (S, S), NAVY)
sd = ImageDraw.Draw(stripes)
for i, col in enumerate([RED, ORANGE, YELLOW, TEAL]):
    sd.rectangle([118, 470 + i * 62, 906, 470 + i * 62 + 34], fill=col)
img.paste(stripes, (0, 0), mask)
d = ImageDraw.Draw(img)
d.ellipse([118, 118, 906, 906], outline=TEAL, width=6)

# crescent moon, upper right inside patch
d.ellipse([668, 205, 812, 349], fill=YELLOW)
d.ellipse([712, 190, 836, 334], fill=NAVY)
for x, y in [(250, 300), (330, 235), (205, 405), (620, 250)]:
    d.polygon([(x, y - 16), (x + 5, y - 5), (x + 16, y), (x + 5, y + 5),
               (x, y + 16), (x - 5, y + 5), (x - 16, y), (x - 5, y - 5)], fill=CREAM)

# robot operator head: bold silhouette
d.rounded_rectangle([322, 330, 702, 660], radius=90, fill=CREAM, outline=INK, width=14)
d.rectangle([282, 455, 322, 560], fill=ORANGE, outline=INK, width=10)   # ear pods
d.rectangle([702, 455, 742, 560], fill=ORANGE, outline=INK, width=10)
d.line([512, 330, 512, 262], fill=CREAM, width=16)                      # antenna
d.ellipse([486, 214, 538, 266], fill=RED, outline=CREAM, width=8)
# visor with two glowing eyes
d.rounded_rectangle([368, 408, 656, 528], radius=58, fill=INK)
d.ellipse([420, 442, 478, 500], fill=TEAL)
d.ellipse([546, 442, 604, 500], fill=TEAL)
d.ellipse([438, 452, 456, 470], fill=CREAM)
d.ellipse([564, 452, 582, 470], fill=CREAM)
# mouth grille + chest light row
for i in range(5):
    x = 452 + i * 30
    d.line([x, 566, x, 606], fill=INK, width=12)
d.rounded_rectangle([402, 660, 622, 742], radius=34, fill=TEAL, outline=INK, width=12)
for i, col in enumerate([YELLOW, RED, CREAM]):
    cx = 462 + i * 50
    d.ellipse([cx - 15, 686, cx + 15, 716], fill=col, outline=INK, width=5)

# lettering: straight, huge, correctly spelled
bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def centered(text, y, size, fill, stroke=0, stroke_fill=INK):
    f = ImageFont.truetype(bold, size)
    box = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    d.text(((S - (box[2] - box[0])) / 2 - box[0], y), text, font=f, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill)

centered("NIGHT SHIFT", 138, 86, CREAM, stroke=3)
centered("OPERATOR", 762, 92, YELLOW, stroke=4)
centered("EST. 03:00", 852, 40, CREAM)

img.save("art.png")
print("art.png", img.size)
