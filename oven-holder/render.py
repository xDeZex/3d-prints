#!/usr/bin/env python3
"""Render views.png from oven_holder.scad (dimension labels match the default parameters only roughly if changed)."""
import math, os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
src = open("oven_holder.scad").read()
P = {k: float(v) for k, v in re.findall(r"^(\w+)\s*=\s*(-?[\d.]+);", src, re.M)}
tmp = tempfile.mkdtemp()
env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
W, H = 1100, 850

def render(part, cam, name):
    out = f"{tmp}/{name}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "--colorscheme=Tomorrow", "--projection=o",
                    "-D", f'part="{part}"', f"--imgsize={W},{H}", f"--camera={cam}", "-o", out,
                    "oven_holder.scad"], env=env, check=True, capture_output=True)
    return Image.open(out).convert("RGB")

DIST, CY, CZ = 520, -5, 28
views = [("iso (from front, right of the holder)", render("scene", "70,0,15,65,0,35,850", "iso")),
         ("side, seen from the right standoff", render("scene", f"0,{CY},{CZ},90,0,90,{DIST}", "side")),
         ("front", render("scene", "40,0,25,90,0,0,1100", "front")),
         ("from behind (glass and tablet hidden): tab under standoff", render("rear", "90,0,0,65,0,150,800", "rear"))]

f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
k = H / (DIST * 2 * math.tan(math.radians(11.25)))
px = lambda y, z: (W / 2 + (y - CY) * k, H / 2 - (z - CZ) * k)   # side view: right = towards glass
d = ImageDraw.Draw(views[1][1])

def dim(a, b, text, at):
    d.line([px(*a), px(*b)], fill=(200, 0, 0), width=2)
    for p in (a, b):
        x, y = px(*p); d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(200, 0, 0))
    d.text(px(*at), text, font=f(19), fill=(160, 0, 0))

glass = P["bar_d"] / 2 + P["bar_glass"]
a = math.radians(P["lean"])
Rc = P["bar_d"] / 2 + P["bore_play"] + P["clip_t"]
s_top = (Rc * math.cos(a) + glass) / math.sin(a)
s_bot = s_top - P["tab_h"] - 2 * P["case_side"]
dim((P["bar_d"] / 2, -30), (glass, -30), f'bar-glass {P["bar_glass"]:g}', (8, -33))
bx, bz = -(Rc * math.cos(a) - s_bot * math.sin(a)), Rc * math.sin(a) + s_bot * math.cos(a)
dim((-55, bz), (-55, 0), f"ledge ~{-bz:.0f} below bar axis", (-100, -48))
d.text(px(-95, 95), f'lean {P["lean"]:g} deg\ntop rests on glass', font=f(19), fill=(0, 0, 0))
def label(at, to, text):
    d.line([px(*at), px(*to)], fill=(90, 90, 90), width=1)
    x, y = px(*at)
    d.text((x + 5, y - 11), text, font=f(19), fill=(0, 0, 0))

label((45, 20), (4, 3), f'bar dia {P["bar_d"]:g}')
label((45, 6), (25, 3), f'standoff, height {P["standoff_h"]:g} (guess)')
label((45, -11), (25, -11), "tab, 1 mm under standoff")

sheet = Image.new("RGB", (2 * W, 2 * H + 50), "white")
s = ImageDraw.Draw(sheet)
s.text((20, 10), "Oven tablet holder, DRAFT. orange = holder, blue = tablet in case, light grey = bar, dark grey = standoffs, pale blue = oven glass",
       font=f(26), fill=(0, 0, 0))
for i, (title, im) in enumerate(views):
    ImageDraw.Draw(im).text((15, 10), title, font=f(24), fill=(0, 0, 0))
    ImageDraw.Draw(im).rectangle([0, 0, W - 1, H - 1], outline=(180, 180, 180))
    sheet.paste(im, ((i % 2) * W, 50 + (i // 2) * H))
sheet.save("views.png")
