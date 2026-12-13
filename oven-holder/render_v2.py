#!/usr/bin/env python3
"""Render views_v2.png from oven_holder_v2.scad."""
import math, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

os.chdir(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
W, H = 1100, 850

def render(part, cam, name):
    out = f"{tmp}/{name}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "--colorscheme=Tomorrow", "--projection=o", "-D", f'part="{part}"',
                    f"--imgsize={W},{H}", f"--camera={cam}", "-o", out, "oven_holder_v2.scad"],
                   env=env, check=True, capture_output=True)
    return Image.open(out).convert("RGB")

DIST, CY, CZ = 400, -2, 12
XS = 215
views = [("assembled: orange = clamp holder, green = plain holder", render("scene", "90,0,30,65,0,30,850", "iso")),
         ("side profile, cut through the standoff clamp at the screw (mm)", render("profile", f"{XS},{CY},{CZ},90,0,90,{DIST}", "side")),
         ("clamp close-up, from behind (glass hidden)", render("closeup", f"{XS},12,-5,68,0,142,300", "close")),
         ("the two parts as printed (bar axis up, no supports)", render("parts", "10,30,5,55,0,40,420", "parts"))]

f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
k = H / (DIST * 2 * math.tan(math.radians(11.25)))
px = lambda y, z: (W / 2 + (y - CY) * k, H / 2 - (z - CZ) * k)   # right = towards glass
d = ImageDraw.Draw(views[1][1])
RED = (180, 0, 0)

def dim(a, b, text, at):
    d.line([px(*a), px(*b)], fill=RED, width=2)
    for p in (a, b):
        x, y = px(*p); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED)
    d.text(px(*at), text, font=f(20), fill=RED)

def lead(a, b):
    d.line([px(*a), px(*b)], fill=(150, 90, 90), width=1)

# y here is distance toward the glass: bar axis 0, standoff 7.5 .. 37.5; flat top 2.5 below the bar's top (z = 5)
dim((7.5, 22), (37.5, 22), "30", (19, 29))
for y in (7.5, 37.5):
    lead((y, 6), (y, 23))
dim((43, 5), (43, -9), "14 at oven end", (45, 2))
lead((37.5, 5), (44, 5)); lead((37.5, -9), (44, -9))
dim((2, 5), (2, -4), "", (0, 0))
lead((2, -4), (45, -28)); d.text(px(46, -25), "9 at handle end", font=f(20), fill=RED)
dim((-12, 7.5), (-12, 5), "", (0, 0))
lead((-12, 6), (-20, 26)); d.text(px(-52, 33), "top 2.5 below\nbar top", font=f(20), fill=RED)
lead((0, 7.5), (-13, 7.5)); lead((8, 5), (-13, 5))
d.text(px(-60, -52), "top jaw / standoff / bottom jaw, cut at the M3 screw hole (from below)\n(channel fits a 2-3 mm drop; the screw takes up the play)", font=f(18), fill=(0, 0, 0))

sheet = Image.new("RGB", (2 * W, 2 * H + 50), "white")
ImageDraw.Draw(sheet).text((20, 10), "Oven tablet holder, DRAFT 2. blue = tablet in case (10 mm), light grey = bar, dark grey = standoff, pale blue = glass",
                           font=f(26), fill=(0, 0, 0))
for i, (title, im) in enumerate(views):
    di = ImageDraw.Draw(im)
    di.rectangle(di.textbbox((15, 10), title, font=f(24)), fill=(248, 248, 248))
    di.text((15, 10), title, font=f(24), fill=(0, 0, 0))
    di.rectangle([0, 0, W - 1, H - 1], outline=(180, 180, 180))
    sheet.paste(im, ((i % 2) * W, 50 + (i // 2) * H))
sheet.save("views_v2.png")
